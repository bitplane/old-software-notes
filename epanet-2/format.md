# EPANET 2 `.net` project file

Binary stream of Delphi TWriter values: a type byte then data. 00 list end, 01 list start, 02 int8, 03 int16, 04 int32,
05 80-bit extended float, 06 short string (length byte), 08 false, 09 true. A few bytes in the display settings near the
end are other tags (not decoded).

Order (from `tools/epanet_net.py`, which read all four .net test files):
1. string `<EPANET2>`, int 20008, ten ints (counters, not decoded), '', empty list.
2. int 39, then 39 strings: analysis options in this order: flow units, headloss, specific gravity, viscosity, trials,
   accuracy, if unbalanced, default pattern, demand multiplier, ... quality, reaction, time and energy settings. A bool.
3. patterns: count; id, comment, list of multiplier strings.
4. curves: count; id, comment, type, list of x strings, list of y strings.
5. junctions: count; id, X (float), Y (float), int 26, 26 strings, list (extra demands).
   Strings: description, tag, elevation, base demand, pattern, demand categories, ... last used 'CONCEN' (source type).
6. reservoirs, then tanks: count; id, X, Y, 26 strings (no list). Tank: desc, tag, elevation, init, min, max, diameter,
   min volume, volume curve, mixing model.
7. pipes, pumps, valves: count; id, start node id, end node id, vertex count, X Y per vertex, int 26, 26 strings.
   Pipe: desc, tag, length, diameter, roughness, loss coeff, status. Pump: desc, tag, curve, power, speed?, pattern,
   status. Valve: desc, tag, diameter, type, setting, loss coeff, fixed status.
8. controls list, rules list (both empty here).
9. labels: count; text, X, Y, anchor node, font name, size, bold, italic, int, string.
10. map dimensions (4 floats), int map units (3 = None), backdrop file string, backdrop offsets; then map options, legend
    intervals, defaults and preferences (not decoded).
Properties are stored as the text typed. No file paths, user names or dates were found in the test files.

The `.inp` export is the plain text EPANET input format: [JUNCTIONS] ... [PIPES] ... [COORDINATES], [VERTICES], [LABELS],
[BACKDROP]; described in the help (Users Manual appendix not included in the HLP). `.map` holds [COORDINATES], [VERTICES],
[LABELS], [BACKDROP] only. `.scn` holds [DEMANDS], [DIAMETERS], [ROUGHNESS], [QUALITY], [REACTIONS], [CONTROLS].
