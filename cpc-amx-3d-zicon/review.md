# Review notes (29 Dec 2026, second pass: guide followed in the program)

Followed as written: the box (TubeMaker, rotate, Change Drive, save, clear, load), then restart and load. Missing was: Change Drive again after a restart.

Tried and confirmed (Caprice32, CPC 6128): extrusion (100), Auto centre, Mirror X + save + reload, lasso (move one point), Edit add/take/crush (crush skips the second of two neighbouring unused points), LOAD two Files + 1/2 + save, all Status values seen, Dist and Rot prompts, catalogue, copyright box, disc error, "CLEAR Memory" message, Screen save and `MODE 2:LOAD` of it, Graphics export (writes nothing; "Bad command / Ready" the second time after Change Drive), f0 recovery, Plotter, Epson prompt (Cancel), Colours 1/0/26, SphereMaker (8, 200), EXIT.

Wrong in the guide before: settings after LOAD two come from the first file (not the second); one rotate press turns the full Rot value; "stays flat" and "Execute does nothing" were the key buffer.

Still open:
- Re-Origin: the prompt closed after a pointer move / Move and the object never moved. Cause not found in lines 2350-2400.
- Listing only: rotation directions, joins missing with several sketch runs, lasso rotate/distance push, Epson print itself, OUT OF MEMORY, BASIC 1.1 need, SphereMaker's quiet return below 2 sides, "Division by zero" after Change Drive (seen once, first pass).
- TWO.3D was saved but not reloaded, so it is not in testdata.
