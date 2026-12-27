"""Write classic seccomp BPF. Wine needs Unix sockets and no IP sockets."""
import ctypes
import errno
import os
import socket

seccomp = ctypes.CDLL("libseccomp.so.2")
seccomp.seccomp_init.argtypes = [ctypes.c_uint32]
seccomp.seccomp_init.restype = ctypes.c_void_p
seccomp.seccomp_arch_add.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
seccomp.seccomp_syscall_resolve_name.argtypes = [ctypes.c_char_p]
seccomp.seccomp_rule_add.argtypes = [ctypes.c_void_p, ctypes.c_uint32, ctypes.c_int, ctypes.c_uint]
seccomp.seccomp_export_bpf.argtypes = [ctypes.c_void_p, ctypes.c_int]

class Comparison(ctypes.Structure):
    _fields_ = [("arg", ctypes.c_uint), ("op", ctypes.c_uint),
                ("datum_a", ctypes.c_uint64), ("datum_b", ctypes.c_uint64)]

context = seccomp.seccomp_init(0x7fff0000)
assert context
assert seccomp.seccomp_arch_add(context, 0x40000003) == 0
deny = 0x00050000 | errno.EPERM
for name in (b"socket", b"socketpair"):
    number = seccomp.seccomp_syscall_resolve_name(name)
    assert seccomp.seccomp_rule_add(context, deny, number, 1,
                                    Comparison(0, 1, socket.AF_UNIX, 0)) == 0
for name in (b"io_uring_setup", b"ptrace", b"process_vm_readv", b"process_vm_writev"):
    number = seccomp.seccomp_syscall_resolve_name(name)
    assert seccomp.seccomp_rule_add(context, deny, number, 0) == 0
with open("wine-filter.bpf", "wb") as output:
    assert seccomp.seccomp_export_bpf(context, output.fileno()) == 0
