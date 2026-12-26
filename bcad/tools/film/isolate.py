"""Run DOSBox-X with filesystem access limited to its work area and runtime files."""
import ctypes as c
import errno
import os
from pathlib import Path
import socket
import sys

libc = c.CDLL(None, use_errno=True)
seccomp = c.CDLL("libseccomp.so.2")
seccomp.seccomp_init.argtypes = [c.c_uint32]
seccomp.seccomp_init.restype = c.c_void_p
seccomp.seccomp_syscall_resolve_name.argtypes = [c.c_char_p]
seccomp.seccomp_rule_add.argtypes = [c.c_void_p, c.c_uint32, c.c_int, c.c_uint]
seccomp.seccomp_load.argtypes = [c.c_void_p]

class PathRule(c.Structure):
    _layout_ = "ms"
    _pack_ = 1
    _fields_ = [("access", c.c_uint64), ("fd", c.c_int)]

class Argument(c.Structure):
    _fields_ = [("arg", c.c_uint), ("op", c.c_int),
                ("value", c.c_uint64), ("unused", c.c_uint64)]

def checked(result):
    if result < 0:
        error = c.get_errno() if result == -1 else -result
        raise OSError(error, os.strerror(error))
    return result

if os.uname().machine != "x86_64" or libc.syscall(444, 0, 0, 1) < 3:
    raise SystemExit("Landlock ABI 3 required on x86-64")
base = Path(__file__).resolve().parent.parent
rights = c.c_uint64((1 << 15) - 1)
read = (1 << 0) | (1 << 2) | (1 << 3)
checked(libc.prctl(38, 1, 0, 0, 0))
rules = checked(libc.syscall(444, c.byref(rights), c.sizeof(rights), 0))
for path, access in [
    (base, rights.value), ("/usr", read), ("/etc", read),
    ("/proc/self", read), ("/sys/devices/system/cpu", read),
    ("/tmp/.X11-unix", read), ("/dev/null", 6),
    ("/dev/zero", 6), ("/dev/urandom", 4),
]:
    fd = os.open(path, os.O_PATH | os.O_CLOEXEC)
    rule = PathRule(access, fd)
    checked(libc.syscall(445, rules, 1, c.byref(rule), 0))
    os.close(fd)
checked(libc.syscall(446, rules, 0))
os.close(rules)

ctx = seccomp.seccomp_init(0x7fff0000)
if not ctx:
    raise RuntimeError("could not initialize seccomp")
deny = 0x00050000 | errno.EAFNOSUPPORT
for name in (b"socket", b"socketpair"):
    number = seccomp.seccomp_syscall_resolve_name(name)
    # SCMP_CMP_NE against AF_UNIX, for the controlled local X display only.
    checked(seccomp.seccomp_rule_add(ctx, deny, number, 1, Argument(0, 1, socket.AF_UNIX, 0)))
for name in (b"io_uring_setup",):
    number = seccomp.seccomp_syscall_resolve_name(name)
    checked(seccomp.seccomp_rule_add(ctx, deny, number, 0))
checked(seccomp.seccomp_load(ctx))
os.execvp(sys.argv[1], sys.argv[1:])
