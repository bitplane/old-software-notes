# Terrain Tools findings against the drawing-model survey

The baseline is `shared/notes/survey.md`, including points 85–88. These are proposed additions for review. No numbers have been allocated in the shared survey.

## Terrain inputs can carry constraints on a surface generated from them

SEAM, BREAK and BREAK7 have the same two XYZ vertices, order, comments and feature name. Their plan drawings agree. BREAK and BREAK7 set a feature bit and each attaches a numeric spacing. The program's property dialog reports 10 and 7 respectively. Terrain Help explains what the spacing does. The terrain generator interpolates extra samples along such a line so that the triangulation follows changes in ground slope. Help also documents boundary polygons named TBND with inclusion/exclusion, slope and length filtering, and features whose heights and extra intersection vertices are obtained by draping them over the result.

Point 66 already represents named survey points, elevations and lines tied to them. Points 21, 53 and 61 already cover surface geometry, trims and construction from outlines. The measured addition is an authored line's **role in constructing a terrain surface**, with its own resampling distance in drawing units. A line can look identical while that role or spacing changes. Preserve the authored feature, the role, its numeric spacing, and links to the resulting surface where an input format supplies them. If presenting only a finished mesh, keep it separately from the constraints that regenerate it. The example work did not decode or compare the finished topology of native TINs.

The drape dependency, area-selection rules and derived cut/fill report fields are documented in Terrain Help. The TLT holds calculation parameters and report-related fields. Without independent labelled examples, the exact stored relationships for those areas of the model remain candidates. Point 86 already covers reports with quantities. A potential additional distinction is a report whose results depend on two specific surfaces and a boundary in one of them.

## A raster feature has an explicit map placement

RASTER stores a separate image basename, XY of a reference corner, an independent scale per pixel axis, rotation, the pixel dimensions, and additional display settings. The TER also stores a finished closed footprint. After reopening, the same 80 × 60 BMP is drawn at the new scale and orientation. The placement fields retain independent X and Y scales of 1.25 and 2.5, and 15° rotation.

The survey's raster fallback offers a frame and name, and it already lists embedded or linked material and ordinary object transforms. An image-link object needs an explicit **pixel-to-project placement** and its anchor convention. A frame is a useful rendering fallback. Keep the original image reference and placement metadata so the reader can reattach the scan or transform between image pixels and survey coordinates. Preserve the program's display options when known. The fixture establishes a local affine placement. Neither a geodetic coordinate system identifier nor a multi-point distortion correction has been established in these files.
