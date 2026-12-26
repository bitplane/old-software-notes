#!/usr/bin/env python3
"""Guard Wine 11.0's file browser while the custom dialog is initializing."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, unpack_from

parser = ArgumentParser(description=__doc__)
parser.add_argument("source", type=Path, help="Wine's original i386 comdlg32.dll")
parser.add_argument("destination", type=Path, help="write a separate patched copy")
args = parser.parse_args()
data = bytearray(args.source.read_bytes())
expected_sha256 = "e6cf50e38f1e7ce5bd5d1584ac77edd7f67f410fb89e503ff673a4b648b35023"
if sha256(data).hexdigest() != expected_sha256:
    parser.error("unrecognized Wine DLL build")
if args.destination.resolve() == args.source.resolve():
    parser.error("choose a separate destination")

def branch(opcode, address, target):
    return opcode + pack("<i", target - address - len(opcode) - 4)

# This build maps the first section at matching file offsets and RVAs.
# Ignore a premature OK command from a custom dialog while its shell browser
# is still uninitialized. The usual popup initializes the browser right after.
hook = 0xE3BF
guard = 0x31080
original = bytes.fromhex("89 85 18 f9 ff ff")  # mov [ebp-0x6e8], eax
trampoline = (
    bytes.fromhex("85 c0 74 11 83 78 30 00 74 0b")
    + original
    + branch(b"\xe9", guard + 16, hook + len(original))
    + bytes.fromhex("31 c0")  # return FALSE through the normal epilogue
    + branch(b"\xe9", guard + 23, 0xE755)
)
pe_offset = unpack_from("<I", data, 0x3C)[0]
optional_header_size = unpack_from("<H", data, pe_offset + 20)[0]
text_section = pe_offset + 24 + optional_header_size
assert data[text_section:text_section + 8] == b".text\0\0\0"
assert data[hook:hook + len(original)] == original
assert not any(data[guard:guard + len(trampoline)])
data[hook:hook + len(original)] = branch(b"\xe9", hook, guard) + b"\x90"
data[guard:guard + len(trampoline)] = trampoline
data[text_section + 8:text_section + 12] = pack("<I", guard + len(trampoline) - 0x1000)
with args.destination.open("xb") as patched:
    patched.write(data)
