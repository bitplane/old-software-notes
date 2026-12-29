# Files the demo loads (first bytes only; not decoded, no reader)

Big-endian binary, each starting with an 8-byte word. Seen in the supplied files:

| Kind | Starts with | Example (bytes) |
|---|---|---|
| object | `object `, 00 | Objects/mattlamp (1838); object name `mattlamp` follows at offset 8 |
| animation (scene) | `animatia` | Animations/candlescene (60014) |
| materials | `materia`, 00 | Materials/materials (2500); name at offset 12 (`bumpy`), picture path as text (`Real:bumpmaps/irregular`) |

Which later or earlier versions' files the demo reads is not known. A file of another kind: "Not a Real 3D object".
