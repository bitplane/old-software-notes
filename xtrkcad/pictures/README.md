# Screen and reader pictures

| Picture | What to look for |
| --- | --- |
| [Menus](menus.png) | Edit, Tools, Macro and Help command lists. |
| [Describe](describe.png) | Curve radius, centre and endpoints in the status line. |
| [Draw](draw.png) | The old Draw palette with options for line, arc, circle and box. |
| [Designer](designer.png) | The turnout designer choices. |
| [Turnout placement](turnplace.png) | The original left turnout and its placement preview. |
| [Metric](metric.png) | Room size displayed in centimetres with the HO scale option visible. |
| [Ruler](ruler.png) | Screen ruler drawn over WIDE. Its ticks are absent from the layout file. |
| [Version message](modern-warning.png) | 1.1.2 refuses a version 12 file. |

The comparison panels put a crop of the native bitmap on the left and a raster of the reader's geometry on the right. The preview uses the same model-unit scale and crop in both panels.

- [Eased corner](compare-eased.png). All 605 rendered centreline pixels are within three pixels of the native ink at 10 dpi. The native print shows both rails and join marks.
- [Siding](compare-siding.png). All 236 rendered pixels are within two pixels of the native ink at 5 dpi.
- [Draw shapes](compare-shapes.png). 484 of 485 rendered pixels are within two pixels of the native ink at 5 dpi.
- [Shed](compare-struct.png). The off-centre extension is on the same side. All 32 rendered pixels are within two pixels at 5 dpi.

The [testdata pictures](../../testdata/pictures/) show all layouts after reopening in a fresh Wine prefix.

The [bitmap comparison tool](../tools/compare-bitmaps.py) regenerates the panels with Pillow. Use a radius of three pixels for EASED and two pixels for the other panels.
