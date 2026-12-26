"""Permit local X11 sockets and restrict host files before starting DOSBox-X."""
import ctypes
import errno
import os
from pathlib import Path
import socket
import sys

lib = ctypes.CDLL("libseccomp.so.2", use_errno=True)
allow = 0x7FFF0000
deny = 0x00050000 | errno.EPERM

class Argument(ctypes.Structure):
    _fields_ = [
        ("index", ctypes.c_uint),
        ("operator", ctypes.c_int),
        ("first", ctypes.c_uint64),
        ("second", ctypes.c_uint64),
    ]

lib.seccomp_init.argtypes = [ctypes.c_uint32]
lib.seccomp_init.restype = ctypes.c_void_p
lib.seccomp_syscall_resolve_name.argtypes = [ctypes.c_char_p]
lib.seccomp_rule_add_array.argtypes = [
    ctypes.c_void_p, ctypes.c_uint32, ctypes.c_int, ctypes.c_uint,
    ctypes.POINTER(Argument),
]
lib.seccomp_load.argtypes = [ctypes.c_void_p]
context = lib.seccomp_init(allow)
if not context:
    raise RuntimeError("Cannot initialize seccomp")
for name in (b"socket", b"socketpair"):
    family = Argument(0, 1, socket.AF_UNIX, 0)  # SCMP_CMP_NE
    if lib.seccomp_rule_add_array(
        context, deny, lib.seccomp_syscall_resolve_name(name), 1,
        ctypes.byref(family),
    ) != 0:
        raise RuntimeError(f"Cannot restrict {name.decode()}")
if lib.seccomp_load(context) != 0:
    raise RuntimeError("Cannot load socket restrictions")

work = Path.cwd()
read = "execute,read-file,read-dir"
write = read + ",write-file,remove-file,make-dir,make-reg,refer,truncate"
args = ["/usr/bin/setpriv", "--no-new-privs", "--landlock-access", "fs"]
for directory in ("/usr", "/etc", "/tmp/.X11-unix"):
    args += ["--landlock-rule", f"path-beneath:{read}:{directory}"]
for device in ("/dev/null", "/dev/zero", "/dev/urandom"):
    args += ["--landlock-rule", f"path-beneath:read-file,write-file:{device}"]
args += ["--landlock-rule", f"path-beneath:{write}:{work}"]
args += ["--", *sys.argv[1:]]
env = {
    "PATH": "/usr/bin:/bin",
    "HOME": str(work / "sandbox-home"),
    "XDG_RUNTIME_DIR": str(work / "sandbox-home"),
}
for name in ("DISPLAY", "SDL_VIDEODRIVER", "SDL_AUDIODRIVER",
             "ALSOFT_DRIVERS", "DBUS_SESSION_BUS_ADDRESS"):
    if name in os.environ:
        env[name] = os.environ[name]
os.execve(args[0], args, env)
