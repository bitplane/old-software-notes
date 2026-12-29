# Explored (29 Dec 2026)

## For the writer / reviewer
Tried: start of both sides; HLP; EDT with N, M, SPACE, P, A, V, K, C, DEL, ESC; CCL0-4, ERA, EFF, INK1, SYS (name), SAV, LOD, IMG,
EXP, SHF, SHL, SHT, SHP, SH3, POV. Everything else is from message texts and a disassembly (`z80dasm` on a RAM dump; command jump
table at &4D79, letters at &4CF2, editor key tests at &4F6B).
Open, most useful first: COP, TLC/TLO/TLI/TIO, ECH, RTC/RTO, PAN, ZAV, MAD/MAC/RPT/MOD, editor E/G/W/COPY, SYS switches, INK0/2/3,
TXT, AXE, FLS, BOR, GRI, IMO, SPO, FIN, IMP, ATT, BIP/BON/BOF.
Traps: leftover data at start; LOD needs CCL; silent full disk; lost keys on a busy machine (check node counts).

Second pass (29 Dec): followed the guide's drawing; ran A, E, G, W, COPY, decimals in N, AXE, BOR, FLS, EXP, GRI3, ZAV
(first corner). Results in review.md; the checklist below is from the first pass.

## Checklist
- [x] HLP: list (shots hlp-1). On side B the list seen after 8 s stopped after `ZAV EXP`: retry
- [x] EDT/ESC; `Dessinez...!`
- [x] N: blank X once took the crosshair X (1.59997); digits typed give exact values
- [x] M: `NOEUD` + `NOUVEAUX` lines; blank gave 0
- [x] SPACE, V, K: as in guide (links checked in saved files)
- [x] P: nearest on screen; with all nodes on one point it took the last (node 8 of 8); in another run node 1. Retry after POV+SHP
- [x] A: draws a second crosshair at the node
- [x] C: plan 1, Z 0, centre 0 0, radius 200, 0-360 step 45 -> 8 nodes, no links
- [ ] W: two tries, no file saved afterwards (disk full), effect not confirmed
- [ ] E, G, COPY (from code and texts)
- [x] ERA (count 0; no redraw), CCL0, CCL1, EFF, INK1
- [x] POV 1000/30/60/600 + SHP: perspective square
- [x] SH3, SHT, SHF, SHL; IMG
- [x] EXP: drew the square much larger (as a slanting line before any POV)
- [x] SYS screen, name entry; [ ] its switches
- [x] SAV (.BIN, .BAK on overwrite; silent when disk full), LOD (needs CCL afterwards)
- [ ] COP, TLC, TLO, TLI, TIO, ECH, RTC, RTO, SPO, PAN, AXE, ZAV, IMO, FLS, BOR, MAC, MAD, RPT, MOD, ATT, BIP, BON, BOF, FIN, IMP, TXT, GRI
