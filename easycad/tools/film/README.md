# Recording the EasyCAD gasket

Copy these tools to a private work folder. Set up EasyCAD 4.50 with
`./setup-guest WINDOWS_C PACKED_450`. The installed Windows 3.1 C drive needs
Apple LaserWriter on FILE: for the PostScript readback. The Windows source and
packed application locations used in rehearsal are described in
[the plan](../plan/steps.md).

Replace the display numbers with assigned hidden displays and set
`WORKSHOP` to the workshop root. In the rehearsal guest run
`./run-take 1340 rehearse rehearsal`. Use a separate fresh guest for the
filming commands below so the take starts on `WORK.ECW`.

```sh
mkdir -p recorded
python3 take.py voice recorded/voice --workshop "$WORKSHOP"
./run-take 1341 record recorded --tempo 1.40
python3 cut.py recorded easycad.mp4 script.md --tempo 1.40
./run-take 1342 exports testdata
cp recorded/hide.png testdata/cut-shape.png
```

The take is one pass through the actual Windows interface. The recorded
pointer and typed commands are stretched back to the narration's pace.
The full guest view keeps its 4:3 aspect ratio. The first and last shots
crop to the drawing so the sizes can be read. The first shot comes from
the same readback as the closing shot. The film is 1080p at 30 fps with
the workshop voice leveled to about −16.5 LUFS.

`take.py` is the action and narration sheet. It writes a capture, cue times
and stills. `drive.py` follows the real guest arrow and the entity pick
box so mouse actions can reach their target through the emulated mouse.
`cut.py` restores the narration pace, reorders the opening shot and
generates the timed transcript. `exports.py` opens the filmed native file
in a fresh Windows session before obtaining the exports and readbacks.
Dependencies include DOSBox-X, Xvfb, xauth, xdotool, Pillow, NumPy,
FFmpeg, ImageMagick and Ghostscript.
