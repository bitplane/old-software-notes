# Perspektive 1.1: review notes (Claude Sonnet, 29 December 2026)

Run in Hatari 2.6.1, mono ST, 4 MB, EmuTOS 1.4 US (see how-to.md). Real TOS, German TOS and colour modes not tried.

## Checked against the guide in the running program
HUT.PER typed exactly as printed loads and is right with Hidden on; zoom keys; α=90 by Alt+K; save, quit, emulator restart, reopen; the added pole and `4 15 16 15`; Show Objekt stepping through faces of one number; arrow pan survives reload and `=`; load-with-Hidden glitch (third sighting, ^H twice cures it); Alt+V / Alt+W do nothing; a minus in an angle field gives a wrong turn (-900000 turned 180°); negative shift -2 works.

## Only from the program's texts or README
Author address and request for source; GEM export needs GDOS; 16-bit point numbers; convex faces; same place same number; offset can lower numbers; Enter on Objekt; version 0.9 files; "borderline cases" making much disappear; Turbo C 2.0. That a `-` typed first works in Standort was tried; Mittelpunkt the same kind of field, not typed into.

## Not tried
GemFile, GemImage, Ausdruck, Nummern (all greyed). Flags Sicht: no visible effect, meaning unknown. CAD and AOB not opened in Campus / TechnoBox CAD or Arabesque (their names come from the program's texts; the formats were read from the bytes). Negative Nº-Offset. More than 240 points or faces with more than 9 corners. Close box of Show Objekt (one click did nothing). 

## Seen once: worth a retry
`Panic: Bus Error` text (missing final 9999). Open face, word in file, decimal comma: each hung once. LF-only line ends loading. Return closing the Infos boxes (one pass, five boxes).
