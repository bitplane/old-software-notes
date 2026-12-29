# Pythagoras 10.21 Spanish demo (ADW Software): what has been explored

Legend: [x] tried to completion, [ ] open. "exe" = from the program's own resources (every menu, incl. context and sub-window menus),
not tried. There is NO help file or manual: nothing installed, and the installer (InstallShield) holds none that was installed. "2nd" = for the second explore agent.
Pictures are in testdata/. Scripts: notes/tools/, see how-to.md.

## For the writer
**Tried:** coordinate-list / DXF / DWG R12+2000 import, point numbers, zoom/pan, snap, line, circle, arc, polygon, horizontal text, length dimension, select, info, line edit,
delete, undo, move, rotate, duplicate, copy + paste special, terrain model, contours, volume (and saving its result as text), longitudinal profile, cross sections,
resection, Helmert 2 points, closed traverse, text editor, symbol manager (looked), layers (add), colour dialog, tooltips.
**Only from the exe (menus/dialogs):** roads/alignments, clothoids, coordinate systems, Formato styles, most of Herramientas and Por Defecto, total station, macros.
**Open, most useful first:** alignment tool (roads); coordinate system icon; Formato / Capa on selected objects; open traverse, `Crear Puntos`, Helmert N points, 2d intersections,
Ajustar Elevacion, Cuadricula, Vista-3D, Remover triangulos; other drawing tools (parallel, perpendicular, tangent, 3-point, offset, curves, cut/divide/extend/trim, crop);
SHAPE, data collector, images; Buscar; context menus. **Traps:** see "Traps".

### Finish stage, 29 Dec (on points25 imported)
- [x] Formato > Estilo del Punto > Triangulo and Formato > Color > Rojo on ^A selection: applied at once.
- [x] Formato greys line, text and polygon entries when only points are selected.
- [x] Formato > Capa...: dialog "Cambiar Capa" "Mover el Objeto Seleccionado a la Capa :" list, Cancelar / Ok. Moved 25 points to new layer PRUEBA.
- [x] Capas (^L) columns: V off = layer hidden. S on = its objects are NOT selected by ^A (locked against selection). P: no effect on selecting or display (meaning open).
- [x] Coordinate system tool (row 5 col 4): click origin point, Return, click second point = a system named `1-5` appears in the panel list and is made current at once.
  Origin point 1 (N10 E10 Z100), second point 5 due north: point 25 then reads N 40.000 E 40.000 Z 8.000. The list holds `Local`, `Pagina` (page metres), `1-5`.
- [x] Circle 3 points: point, Return, point, Return, point, Return. Through points 1, 5, 25 (centre N30 E30).
- Line info on hover/click: line 5-6 gave L : 41.23 (correct), and distances `5 <-`, `6 <-`.
- [ ] Parallel: click the line, then a point to one side: box `D :` with Cancelar/Ok. Completing it left no visible line (one try): open.
- [ ] Intersection point: clicked two crossing lines + Return: no visible point (one try): open.
- [ ] Alignment tool (row 6 col 2): points clicked and accepted with Return show as a thick path, but no way found to finish: switching tool, right-click, double-click
  or clicking the last point again all left nothing. Right-click cancels and returns to the arrow. Open.
- Write stage: PARALLEL SOLVED: after `D :` + Return, click start, Return, end, Return. Intersection tool: click the two lines; a point appears
  at the crossing. Point tool: click, Return. `GrabPointer=N` in the prefix stops the clip window. What is tried / open now: see review.md.
- Maker's support articles (later versions, DTM Tools / DTM Design menus that 10.21 does not have): not usable for this version beyond the general idea.

### Order of clicks (screen positions: maximised 1024x768; all verified on this demo)
Icons: x = 15, 38, 60, 83 (columns); y = 328 (row 1) to 499 (row 8). Menus at y=33: Archivos 27, Editar 75, Herramientas 137, Formato 209, Por Defecto 271, Ver y Diseñar 347, Calculos 416.
- **Import points:** Archivos > Importar > Lista de Coordenadas > Ok (format `Nr N E Z (codigo)` is preset) > file name > Open.
- **Zoom in:** magnifier + (row 1, col 3), drag a rectangle: it fills the window (S 1/829 became 1/390). **Zoom out:** magnifier - (col 2), click: 1/390 went back to 1/829.
  **Pan:** hand (col 4), drag. Ver y Diseñar: Zoom Ampliar `>`, Zoom Reducir `<`, Tamaño Real `=`, Tamaño de la Ventana `-`; open drawings are listed at its foot (press the number to switch).
- **Select all:** arrow tool, then ^A (^A with a drawing tool active was not reliable). Selected points show as small squares.
- **Mover (move):** select > ^M (Editar > Mover) > click a base point (boxes N, E, Z appear with `Cancelar`/`Ok`) > type the NEW N, Tab, new E of that point > Return.
  Base N10 E10, typed 20 / 0: everything moved 10 north, 10 west. Return without typing moves nothing.
- **Rotar (rotate):** select > ^R > click the centre > click a second point (the direction) > box `C :` (angle, gon) > type > Return. 100 = a quarter turn CLOCKWISE.
- **Duplicar (copy):** select > ^D > click a base point > type the new N, Tab, E of the copy > Return. A preview follows the mouse; the copy stays selected.
- **Paste special:** select > ^C > Editar > Pega Especial / Reflejo y Escala: dialog "Pegado Especial": `Escalar Datos del [100] %`, `Reflejar` N-axis / E-axis,
  `Z --> Y ; -Y -->Z`, `Esquema de Ajuste`. Ok. With point numbers taken: "Uno o mas de esos numeros de puntos ya estan en uso." > OK. With 50 %, a half-size copy appeared by itself (no click). Mirror boxes not tried.
- **Polygon:** tool row 6 col 1; click corner, Return, next corner, Return, ... then click the first corner again. (A click inside it selected a contour line under the mouse, not the polygon.)
- **Terrain model (DTM):** select the points (greyed otherwise) > Calculos > Modelo de Terreno...DTM > dialog "Nuevo Modelo de Terreno" `Nombre` > Ok. Green triangles.
- **Contours:** Calculos > Curvas de Nivel... (needs a model) > `Elevacion Minima` / `Maxima` / `Intervalo de las Curvas` (preset 100, 108, 1.000 from the data),
  `Estilo` (Punteada), `Ancho` (0.10 mm), `Color` (Negro), `Capa` > Ok. Straight dashed diagonals on the test plane: correct.
- **Volume:** select a polygon (here ^A) > Calculos > Volumenes... (without one: "Para calcular Volumenes, debe tener al menos un Poligono seleccionado.") > dialog
  "Movimiento de Tierras - Volumen dentro del Poligono seleccionado": model, `Elevacion` (preset 0.0: set it), `No de Secciones` 10 or `Distancia` > `Calcular`:
  `Corte` (cut) / `Relleno` (fill). 40x40 m plane z 100..108 over level 100: **Corte 6400.0 m³, Relleno 0.0** = 1600 x 4, as by hand.
  `Guardar Resultados` > Save dialog ("Files of type: Viendo" as shown) > writes a text file: testdata/volumen.txt. (Escape in that dialog: "Calculo cancelado".)
  Sections are parallel to the E axis, numbered from the south.
- **Longitudinal profile:** draw and select a line > Calculos > Perfiles Longitudinales y Secciones Transversales > Perfiles Longitudinales > dialog "Seccion Longitudinal"
  ("La seccion sera copiada al Portapapeles."; `Cota de Referencia` 100.00, `Escala - X` 1/500, `Escala - Z` 1/500, `Datos Horizontales de Distancia`, `Inclir datos del Alineamiento`,
  `Seleccione el Modelo de Terreno...`) > Ok. A NEW drawing opens with the profile (it is on the clipboard too). testdata/profile-line-1-25.png.
- **Cross sections:** select the line > same submenu > Secciones Transversales > "Calculo de las secciones transversales": `Desde` 0.00, `Hasta` 56.57, `Incremento` 5.00;
  `use el ancho del terreno` / `use ancho fijo de` 50 + 50; `Poner 4 seciones por fila`; `Distancia fija` Dx/Dy 50 cm; `Elevacion de Referencia`, scales; `Dibujar secciones en el plano` > Ok.
  New drawing; with Incremento 20: four sections (0, 20, 40, end). Station 20: -20 / 0 / 20, all 102.83 (by hand 102.83). testdata/cross-section-station-20.png.
- **Resection:** Calculos > Inversa o funcion de Pothenot.. > N, E of P1, P2, P3; `P1-P2`, `P1-P3` = angles at the unknown station, gon, clockwise > `Calcular` > `Crear Punto` / `Salir`.
  P1 (200,100), P2 (100,200), P3 (0,0), angles 100 and 250: **N 100.000 E 100.000**, correct. With P3 (0,100) and angle 200 (station on line P1-P3) the result stayed blank, no message.
- **Helmert, 2 points:** Calculos > Transformacion Lineal / Helmert > 2 Puntos... ("N Puntos" and "Use Coordenadas Globales (UTM, Kruger,Lambert)" greyed in an empty drawing) >
  "Transformacion de Coordenadas": `Local CS` n, e and `Global CS` N, E for P1 and P2. P1 (0,0)->(1000,2000), P2 (100,0)->(1000,2200): **d(n) 1000.000, d(e) 2000.000,
  Fi 300.0000** (local north became global east, i.e. +100 gon; Fi is shown the other way round), **f(d) -100.0000** (local minus global length); `Escala` button becomes active.
  `Ok` (apply) and `Examinar Coordenadas` not tried.
- **Closed traverse:** Calculos > Poligonal > Cerrada... > `Nr. de Puntos (n)` = 4 > `Pnt 0` (backsight) N, E and `Pnt 1` (start) N, E > `A` (angle), Tab, `L`, Tab: next station (`<` goes back).
  After station n, station n+1 asks only the closing angle, measured to Pnt 0. Square: Pnt0 (100,0), Pnt1 (100,100); A/L = 100/100, 300/100, 300/100, 300/100, closing 200:
  **f(A) 0.0000, f(xy) 0.000** (Max f 0.0084 / 0.008), position back at 100,100. Closing 300 gave f(A) 100.0000. Boxes `Cierre` and `Crear Puntos` not tried; the label "UnClosed" stayed.
- **Text editor:** Archivos > Abrir Archivos de Texto > Nuevo / Abrir... / recent files. Own menus Archivo (Nuevo ^N, Abrir ^O, Cerrar ^W, Rehacer F1, Guardar ^S, Guardar como,
  Configurar Pagina, Imprimir ^P, Archivos Recientes de Texto), Editar, Ver. Typing works; **Guardar, Guardar como, Imprimir greyed** (Rehacer too, with nothing to redo).
- **Symbol manager:** Archivos > Manejador de Simbolos: Simbolos / Estilo de Lineas (Patrones, Secciones Tipicas greyed), Libreria / Documentos (greyed); library group `Ejemplo`:
  Escalon, Marca, Sumidero, Tapa de Inspeccion; `Dependiente de la escala`, `Rotable`, `Simbolo del Norte`; Renombrar Grupo / Simbolo, Eliminar, Mover a Libreria, Cerrar.

### Greyed until something exists (Calculos, Editar, Ver)
Modelo de Terreno: points selected. Remover triangulos, Curvas de Nivel, Volumenes, Vista-3D: a model. Perfiles, Intersecciones 3d GRAFICAS: a line selected.
Fijar por Minimos Cuadrados: points selected. Never seen active: Centros geometricos, Diseño de Terrazas y Taludes, Area Inclinada, Diseño de Vialidad y Terrazas,
Agregar Obstaculos al Proyecto (they may need a polygon or alignment: not tried).

### Manuals on the web (search results only, pages not read)
No manual or tutorial for version 9-11 turned up in two searches (English, Spanish). The maker's support site has articles, probably for later versions:
pythagorasbv.freshdesk.com/en/support/solutions/articles/ 77000572636 (terrain model), 77000576760 (contours), 77000571949 (edit a model), 77000571795 (levelled terrain),
77000573947 (cut and fill map). A brochure, www.mertind.com/descarga/catalogos/PYTproddesEN.pdf, is reported to mention a manual in several languages.

## Screen
Menu bar; top toolbar with `Capa` (layer) list; left panel: `S : 1/829` (screen scale), unit list (m), NEZ list, coordinate-system list (`Local`), boxes N / E / Z,
32 tool icons. Drawing window `Sin titulo 1 - Plan 1`; dashed rectangle = page. Preferences dialog (exe) offers units m, cm, mm, feet, US feet; Norte-Este / X-Y / Y-X; GON etc.

## Toolbar (tooltips nos. 33-45)
Nuevo (New), Abrir (Open), Guardar (Save, greyed), Imprimir (Print, greyed), Poner pagina (Page setup/place page), Deshacer (Undo), Rehacer (Redo), Cortar (Cut),
Copiar (Copy), Pegar (Paste), Buscar (Find), Copiar atributos del objeto seleccionado (copy attributes), Aplicar atributos copiados al objeto seleccionado (apply them).

## 32 tool icons (tooltips, exact; 4 columns x 8 rows; screen x=15,38,60,83 and y=328,352,376,401,426,450,475,499 when maximised at 1024x768)
| Row | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
|1| Seleccione  Objectos/ Mostrar  info (select/show info) [x] | Reducir (zoom out) | Ampliar (zoom in) | Desplazar (pan) |
|2| Crear punto (point) | Crear Linea (line) [x] | Dibujar paralela (parallel) | Crear perpendicular a linea/arco |
|3| Crear arco tangencial | Crear arco tangencial  a  2 lineas/arcos | Crear arco usando  3 puntos | Crear arco : punto centro + radio |
|4| Crear circulo :  punto centro + radio | Crear circulo usando  3 puntos | Crear punto de  interseccion | Crear objeto paralelo  (desplazado) (offset) |
|5| Crear texto horizontal | Crear texto  alineado (aligned text) | Anotar longitud de la  linea/dimensiones del poligono (dimension) | Crear Sistema de Coordenadas |
|6| Crear poligono | Crear alineamiento (alignment/road axis) 2nd | Crear curva abierta (open curve) | Crear curva cerrada (closed curve) |
|7| Cortar dentro (crop inside) | Cortar fuera (crop outside) | Borrador de imagen (image eraser) | Lasso : borrar data raster (erase raster) |
|8| Cortar objeto (cut object) | Dividir objeto (divide) | Extender linea (extend) | Recortar / Extender / Alinear (trim/extend/align) |

## Archivos (Files)
- [x] Nuevo ^N (new: opens `Sin titulo 2`) · [ ] Abrir Archivo Existente ... ^O (open .PYT/.PPD; no .PYT exists here) · [ ] Cerrar ^W (closes without asking; used on report window)
- [x] Guardar ^S, Guardar como ...: greyed in the demo (but `Guardar Resultados` in Volumenes writes a text file) · [ ] Informacion del Dibujo ... (Proyecto, Nombre, Fecha, Descripcion; exe) · [ ] Manejador de Subdocumentos (sub-documents)
- Importar: [x] Lista de Coordenadas (coordinate list) · [x] DXF / DWG · [ ] SHAPE · SICAD-SQD (greyed) · [ ] Colector de Datos (field data collector) 2nd ·
  Imagen: [ ] Conectar a Archivo (link) / Adjuntar a Documento (embed) · [ ] Lista de Imagenes
- [x] Exportar: whole submenu greyed (Lista de Coordenadas, DXF / DWG, Modelo de Terreno, Imagen, SHAPE, SICAD SQD, Lista de Objetos, Lista de Replanteo)
- [x] Abrir Archivos de Texto (text editor) · Crear ...Simbolos/Estilos/Seccion Tipica: Simbolo, Estilo de Linea, Patron, Seccion Tipica (greyed in an empty drawing)
- [x] Manejador de Simbolos (symbol manager; looked only) · Cargar Libreria de Macros, Manejador de Librerias de Macros, Editor de Macros (all greyed)
- [ ] Seleciona Planilla (sheet/form) · [ ] Impresora... · [ ] Seleccione area de impresion (print area) · Imprime... ^P (greyed, no printer) · Documentos Recientes (greyed)
- [ ] Salir ^Q (quits without asking) · [x] Acerca de... (about; try/about.png)

## Editar (Edit) - all exe unless marked
- [ ] Deshacer ^Z · Rehacer
- Seleccion Global: Todos los Puntos / Lineas / Texto / Poligonos / Alineamientos / Sistemas de Coordenadas · Todo Tipo de Objetos ^A
- Motor de Busqueda y Seleccion... ^F (search and select) · Cortar ^X · Copiar (Panel Pythagoras ^C, Panel de Windows) · Pegar ^V · Pega Especial / Reflejo y Escala (paste special/mirror/scale) · Borrar Del
- Clipping (Fuera/Dentro x Todos los Objetos, Sin Imagenes, Solo Imagenes)
- [x] Mover ^M · [x] Rotar ^R · [x] Duplicar ^D · [x] Pega Especial · Borrar Sistema de Coordenadas
- Adaptar / Imagenes / Polilineas: Guardar Todas las Imagenes Editadas, Convertir a Polilineas, Local -> Pagina, Page -> Local
- Agrupar · Desagrupar · Desempaquetar (explode) · Establecer / Limpiar Area de Impresion
- Estacion Total (2nd): Estacion Local, Estacion 2 puntos, Estacion n puntos, Datos Medidos, Punto de Replanteo

## Herramientas (Tools)
- Activa Macro · Tipo de Puntero (Flecha, Cursor en Cruz, Libre Trazado) · Alinear objecto · Unir ^J · Cortar objecto · Dividir objecto · Intersecciones 3d · Extiende linea
- Clipping (as in Editar) · Simbolo · Texto Enriquecido (rich text) · Alinea Texto Enriquecido · Curva (Abierta, Cerrada)
- Espiral (clothoid, 2nd): Tangencial a linea/arco/circulo; Tangencial a linea y circulo / 2 circulos; K, R y Puntos Conocidos; Espiral - arco-Espiral
- Ajustar Curva / Poligono / Alineamiento (Mover, Agregar, Remover punto) · Lasso, Borrador (Blanco, Negro) · Dimension
- Anotacion: Perimetro / Area / Perimetro y Area del Poligono; Coordenadas; Numero de Punto; Elevacion; xy-Desplazamientos; Comentario; Distancia Horizontal; Distancia Inclinada;
  Acimut; Diferencia en Altura; Pendiente (slope); Radio; Angulo
- Herramientas Privadas

## Formato (Format: changes the SELECTED object)
- Atributos (Pegar por Defecto)
- Estilo del Punto: Oculto, Cruz, X Cruz, Raya, Punto Redondo, Punto Redondo Sin Relleno, Punto Cuadrado, Punto Rectangulo Sin Relleno, Triangulo, Punto de Insercion (Punto ROJO), Punto de Referencia, Punto de Arranque de Talud
- Estilo de Linea: Solida, Rayada, Punteada, Punto y Raya, Raya Punto Punto
- Ancho de Linea: 0.05, 0.09, 0.10, 0.13, 0.15, 0.18, 0.20, 0.25, 0.30, 0.35, 0.40, 0.50, 0.53, 0.60, 0.70, 0.80, 0.90, 1.00, 1.06, 1.10, 1.20, 1.30, 1.40, 1.50, 1.58, 1.60, 1.70, 1.80, 1.90, 2.00, 2.11 mm
- Linea Flecha (Si/No) · Curvatura de Splines 0-10 · Atributos del texto... · Contenido del texto...
- Patron de Poligonos: Ninguno, Horizontal, Vertical, Diagonal 45, Diagonal -45, Cruz, Cercado Simple/Doble (and Abierto), 100/75/50/25/12 % · Poligono ...
- Escala (Simbolo, Texto, Imagen, Linea, Patron) · Alinear (Patron, Texto, Simbolo) · Capa... · Jerarquia Visual (drawing order)
- Color ^K: Negro, Rojo, Amarillo, Verde, Cian, Azul, Magenta, Blanco, Gris, Mas Colores...
- Operaciones y Anotacion: Renumere Puntos, Lista de Coordenadas, Lista de Poligonos, Ajuste Elevacion, Cambie Comentarios, Anotacion (same list as above)

## Por Defecto (Defaults: for NEW objects)
- Snap -- Enganchar: Todos los objetos, Ninguno, Puntos, Simbolos, Lineas, Arcos, Circulos, Clotoides, Polilineas, Curvas, Poligonos, Alineamientos, Textos, Imagenes
- Parametros del Usuario · Estilo del Punto · Libreria de Simbolos · Simbolos en Documentos · Estilo de Linea (+ libraries) · Ancho de la Linea 0.1-2.0 mm · Lineas Flecha · Texto... · Poligono ... · Jerarquia Visual -10..10 · Color
- Parametros del Usuario.....Restaura/Guarda: Manejador, Cargar Texto Estandar, Cargar Comentarios Estandar, Restaurar ^U, Guardar
- Capas/Activar DTM/Confirmacion/Proximo Punto: [x] CAPAS... ^L (layers) · Activar Modelo de Terreno, Modelos de Terreno (2nd) · Confirma Operacion ^T · Escala de Pagina CS (page scale) · Numero del Proximo Punto
- Preferencias generales/Angulos/Lineas/Poligonos...
- Estacion Total / Colector de Campo / Codigos / Tablas (2nd): Exactitud de la Estacion, Colector de Datos marca y modelo, Cargar Descripcion del Codigo, Cargar Tabla de Conversion (4), Cargar Terminos XSeccion/Perfiles

## Ver y Diseñar (View and design)
- Zoom Ampliar > · Zoom Reducir < · Tamaño Real = · Tamaño de la Ventana - (zoom to window) · [x] Mostrar en Pantalla ... ^I · Mostrar Info del Poligono
- Archivos Info de Objetos (external files attached to objects): Atributos, Abrir Archivo Externo, Seleccionar Archivo Externo Shift+D, Carpeta, Activar Shift+V
- Diseño de Vialidad y Terrazas (road and terrace design, 2nd) · Agregar Obstaculos al Proyecto (2nd) · Barra de herramientas (Por Defecto, Capa, Por Defecto-Usuario, Macro)

## Calculos (Calculations) - all 2nd
- Intersecciones 3d GRAFICAS · Centros geometricos · Cuadricula del dibujo / Grilla · Fijar por Minimos Cuadrados (Linea, Arco, Circulo) · Poligonal (Cerrada, Abierta)
- Intersecciones 2d con tablas de Puntos · Inversa o funcion de Pothenot (resection) · Transformacion Lineal / Helmert (2 Puntos, N Puntos, Coordenadas Globales) · Ajustar Elevacion
- Modelo de Terreno...DTM · Remover triangulos en limites · Curvas de Nivel · Volumenes · Perfiles Longitudinales y Secciones Transversales · Vista-3D (Lineas, Cuadricula) · Diseño de Terrazas y Taludes (Pendiente Fija, Longitud Fija) · Area Inclinada

## Profile window menu (exe, 2nd)
Archivo (Generar Perfil Longitudinal, Generar Seccion(es) Transversal(es), Actualizar Plano Horizontal), Editar, Herramientas (Seleccionar, Puntos de Interseccion IPs Vertical,
Secciones Transversales, Subrasante), Formato, Param. Por Defecto (Razon de Escala 1/1-1/10, Curva Vertical Circulo/Parabola, Parametros de Corte y Relleno), Ver en Pantalla, Calculos de Volumen (Corte y Relleno)

## Results

### Demo limits and refusals
- [x] One thing CAN be written: Volumenes > Guardar Resultados (text). Text editor Guardar: greyed.
- Guardar, Guardar como, the whole Exportar submenu, Imprime, macros: greyed. No message appears; ^S does nothing. ^W and ^Q discard without asking.
- The exe holds "Esta funcion NO esta soportada en la version DEMO." and "El numero de lineas nuevas y puntos nuevos esta limitado en la version demo." Neither appeared
  (25 imported points + a few new points and lines). The number is not known.
- Start-up box without a printer: "Pythagoras no puede imprimir. Si desa imprimir  : Use el panel de control para seleccionar el impresor por defector." (sic)

### Importing (Archivos > Importar)
- **Lista de Coordenadas** (testdata/points25.txt): dialog "Importar Datos de COORDENADAS en ASCII ( Texto, Excel)": imported relative to coordinate system `Local`;
  Tipo de Coordenadas: XYZ - NEZ (Rectangular) [default], HDZ (H. Angulo, Dist., Elev.), HVD (H. Angulo, V. Angle, Hd.), HVS (H. Angulo, V.Angle, Sd.);
  Formato: `Nr N E (codigo)`, `Nr N E Z (codigo)` [default], `Nr N E Z Hstat Hrefl (codigo)`. **North comes before East.** Then a file dialog (type "Texto").
  Comma-separated lines with CRLF worked. 25 crosses appear; no report. Point numbers hidden until ^I > Mostrar Numero de Punto (testdata/points25-numbered.png).
- **DXF / DWG**: dialog "Importacion DXF/DWG (Archivos AutoCAD)": Escala del Dibujo DXF / DWG 1/[500]; Importar Bloques: Como Puntos / Como Simbolos [default] / Desempacado;
  Importar Sombreado (hatching): No Importar / Como Simbolos [default] / Desempacado; "Use Tabla de Conversion" greyed. File type
  "AutoCAD Drawing o DXF Archivo". Afterwards a text window "Reporte del estado de la importacion DWG/DXF" counts Puntos, Lineas, Arcos, Circulos, Curvas, Textos,
  Textos enriquecidos, Poligonos, Nuevas Capas, Simbolos, Estilos de Lineas, Patrones. While it is open the menu bar changes to Archivo/Editar/Ver; ^W closes it.
  - testdata/basic.dxf (no HEADER): 4 points, 1 line, 1 arc, 1 circle, 1 text, 4 new layers; layer names and colours kept (basic-dxf-imported.png).
  - DWG **AC1009 (R12)**: worked (dwg-r12-imported.png): lines, rectangle, circle, arc, ellipse (as curve), text, a dimension drawn as lines+text; 12 points, 6 lines, 2 curves, 1 symbol.
    Source: programs/allycad/new/testdata/T20_ALL.DWG.
  - DWG **AC1015 (2000)**: worked (dwg-2000-report.png; 1 arc, 20 new line styles). Source: programs/a9cad/new/testdata/arc-0-90.dwg.
  - Not tried: R13, R14, 2004 and later (the DWG library is OpenDWG of about 2001, so later ones probably fail: inference).
- SHAPE, Colector de Datos, Imagen (BMP, TIF, JPEG per the try run), Lista de Imagenes: not tried. SICAD-SQD greyed.

### Drawing (click a tool icon; then in the drawing)
- **A click proposes a position**: boxes N, E, Z (and L or R) become editable with `Cancelar` / `Ok`. Type values (Tab between boxes), press Return or Ok.
  A click near an existing point snaps to it and shows its number (`-25-`) and Z; then Return (seen with the line tool, which had no Cancelar/Ok in that shot).
- **Line** (Crear Linea): start, Return, end, Return. Typed N 60 E 0, then N 60 E 60: line drawn, ends became points 26, 27. L: shows the length.
  When the automatic number is taken: "El numero de punto asignado por Pythagoras ya esta en uso. Desea asignarle un nuevo Numero?" Yes/No (Yes is default).
  The tool stays active.
- **Circle** centre + radius: centre, Return, a point on the circle (box `R :` 15.26), Return.
- **Arc** centre + radius: centre, Return, start point, Return (R shown), move/click the sweep, box `C : 100.0000` = arc angle (100 = a quarter circle here, so gon), Return.
- **Arc / circle through 3 points**: clicks on empty space did nothing (no boxes); probably needs existing points. [ ]
- **Text** (Crear texto horizontal): one click opens "Edicion de Texto": text box; Alineacion Horizontal (Alineada a la Izquierda) / Vertical
  (Alineado a la Base); Fuente (Fuente para vectores Pythagoras); Tamaño del [10]; Estilo Normal; Tamaño Medio; Color; Subrayado Ninguno; Borde Sin Borde;
  Espacio Lineas Normal; Opacidad No; Orientacion Siempre Horizontal; Jerarquia Visual 0; more below the screen edge. Ok places it at the click.
  Meaning of the two "Tamaño" lists not checked.
- **Dimension** (Anotar longitud): one click on a line writes `-65.39-` at its middle at once. It takes the line's length in m.
- Point tool, parallel, perpendicular, tangent arcs, intersection, offset, aligned text, polygon, curves, crop/eraser/lasso, cut/divide/extend/trim: [ ].

### Select, info, edit
- Arrow tool, click a line: it gets a double outline; panel shows N, E, Z of the clicked spot (Z interpolated), `L : 56.57`, distances to both ends `1 <- 21.22`,
  `25 <- 35.35`. Click a circle: L = circumference (95.87). Clicking a point once showed nothing (but clicks were broken then: retry).
- Double-click a line: "Editar Linea, Arco o Circulo": Comentario, Estilo (Solida), Ancho (0.10 mm), Color (Negro), Jerarquia (0), Capa, Factor de Escala, Rotar.
- Del deletes the selection at once; ^Z brings it back; Rehacer then enabled. ^Z also removed a just-drawn arc.
- ^K with a selection: "Seleccionar Color" palette with `Nr :`, Cancelar, Ok. Applying a colour not tried.

### Layers, view
- Default layer `Datos de Campo` (field data). ^L = "Capas": left Grupos (Use: Ninguno), right Capas (Mostrar: Todas las Capas), columns V P S
  (V presumably visible; P, S not checked), Todas las Capas, name box + Nueva (added `PRUEBA`), Renombrar, Eliminar, Configurar, Remover Capas Vacias, Cancelar, Ok.
  In this box Return with a name typed creates the layer. Layer of new objects = `Capa` list on the toolbar (not tried).
- ^I "Mostrar Informacion en Pantalla": Mostrar Texto, Patrones, Numero de Punto (off), Estilo de Lineas Especiales, Areas (off), el Modelo de Terreno, Imagen; Mostrar Capas.
- Keys: `>` picked the zoom-in tool; `-` (window size) made no visible change on a new page. Ampliar/Reducir/Desplazar otherwise [ ]. `S : 1/829` = screen scale.
- ^N new drawing (`Sin titulo N - Plan 1`); the page is about 105 x 140 m at first (estimate from pixels and scale). Coordinates: N up, E right; `Local` system.

## Traps
0. Seen once, unexplained: after ^Z of a Duplicar each point showed a second small mark beside it (maybe only the screen).
1. (Driving under Wine only) After a dialog, Wine can leave a screen-sized invisible "clip" window that swallows every click while keys still work. act.sh unmaps it.
2. North before East, in the boxes and in import files.
3. No Save, no Export, no warning on close.
4. A click in a drawing tool is only a proposal until Return/Ok.

## Tools stage on points9 (supersedes the "[ ]" / "open" marks above for these)
Results and limits: review.md; order of clicks: guide.md, "Drawing". No status line in the window. Alignment with lines selected first: tool drops the selection.
Positions on points9 after zoom drag (200,290)-(490,550): x = 321/550/779 (E 10/30/50); y = 658/429/200 (N 10/30/50), 16 px lower in a ^N drawing.
