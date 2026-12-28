import ctypes as c
import errno
import os
from pathlib import Path
import sys

# Landlock allows system libraries and this work directory only.
libc = c.CDLL(None, use_errno=True)
libc.syscall.restype = c.c_long
def checked(result):
    if result < 0:
        error = c.get_errno()
        raise OSError(error, os.strerror(error))
    return result

work = Path.cwd().resolve()
abi = checked(libc.syscall(444, 0, 0, 1))
if abi < 3:
    raise RuntimeError("Landlock ABI 3 or later is required")
read = (1 << 0) | (1 << 2) | (1 << 3)
write = ((1 << 15) - 1) ^ read
class Rule(c.Structure):
    _pack_ = 1
    _layout_ = "ms"
    _fields_ = [('access', c.c_uint64), ('parent', c.c_int)]

access = c.c_uint64(read | write)
rules = checked(libc.syscall(444, c.byref(access), c.sizeof(access), 0))
for path, allowed in [(work, read | write), ('/usr', read), ('/etc', read),
                      ('/tmp/.X11-unix', read), ('/dev', read),
                      ('/dev/null', (read | (1 << 1)) & ~(1 << 3))]:
    with_fd = os.open(path, os.O_PATH | os.O_CLOEXEC)
    rule = Rule(allowed, with_fd)
    checked(libc.syscall(445, rules, 1, c.byref(rule), 0))
    os.close(with_fd)
checked(libc.prctl(38, 1, 0, 0, 0))
checked(libc.syscall(446, rules, 0))
os.close(rules)

# Permit Unix-domain sockets for X11; block network socket creation.
seccomp = c.CDLL('libseccomp.so.2')
seccomp.seccomp_init.restype = c.c_void_p
seccomp.seccomp_init.argtypes = [c.c_uint32]
seccomp.seccomp_syscall_resolve_name.argtypes = [c.c_char_p]
seccomp.seccomp_rule_add_array.argtypes = [c.c_void_p, c.c_uint32, c.c_int,
                                         c.c_uint, c.c_void_p]
seccomp.seccomp_load.argtypes = [c.c_void_p]
class Compare(c.Structure):
    _fields_ = [('argument', c.c_uint), ('operation', c.c_int),
                ('first', c.c_uint64), ('second', c.c_uint64)]

ctx = seccomp.seccomp_init(0x7fff0000)
for name, compare in [(b'socket', Compare(0, 1, 1, 0)), (b'io_uring_setup', None)]:
    result = seccomp.seccomp_rule_add_array(
        ctx, 0x00050000 | errno.EPERM, seccomp.seccomp_syscall_resolve_name(name),
        int(compare is not None), c.byref(compare) if compare is not None else None)
    if result != 0:
        raise OSError(-result, os.strerror(-result))
result = seccomp.seccomp_load(ctx)
if result != 0:
    raise OSError(-result, os.strerror(-result))
os.execv(sys.argv[1], sys.argv[1:])
