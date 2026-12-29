# Saved drawing

`SAVE name CODE 32976,w`. Layout in `../guide.md`, "The file"; reader `tools/spectrum_cad.py`. In memory the eight working section addresses are at 0xC52B and are copied to 0x80D0 before saving (from the code), so a snapshot must be read through 0xC52B. Point count 0x80E2, line count 0x80E4. Each line's two point numbers were in low-high order in every file seen. Points are never removed except by clearing all. The demo has a line 4-4. Sections 0 and 3-6 (values 0, 2, 0, 2, 0) were the same in every drawing: meaning unknown.
