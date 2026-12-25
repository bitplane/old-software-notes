# KOMPAS-3D LT V8 Plus: raw notes

By ASCON, 2006, Windows, in Russian. Run under Wine 11 on a hidden 1450x1000 screen, with a Wine desktop of 1026x792. Everything here was seen in the program unless it is marked *(read)* or *(not tried)*. Positions are pixels of that desktop, with the window at its largest.

## Terms

From the licence text in the installer:

- Free, for evaluation and learning, "в течение неограниченного времени" (for unlimited time). Not for commercial use.
- LT itself may be passed on unchanged, not for money.
- Files made with it may be passed on by anyone, free, without asking ASCON.
- The program, its documents and service files may not be changed.

No key and no time limit. Nothing was changed in the program, and nothing was got round.

From DiscMaster item 45568, `CP109 2007.08.iso`, folder `SOFT/soft_sapr/Kompas-3D_LT_V8_Plus`. 38,602,514 bytes, sha256 `e8b3687f6a23f6610e5cc25f8abfab62b032b3c578fd668a59bd025388019de2`. Installed: 81 MB.

## What LT leaves out

*(read in its help, and seen as missing or grey menu lines)* Assemblies, sheet metal, several documents at once, writing DXF, DWG, IGES, STEP and pictures, sheets with several pages, inserted fragments and pictures, dimensions and hatching that follow a view, parts lists, the library manager. The scripting interface may still have calls for some of these. We left them alone.

## Running it

- The installer's `.msi` works in Wine.
- `UseEGL=N` under Wine's `X11 Driver` key, or the 3D view is painted only in part.
- After a menu, black patches stayed in the 3D view. `keepwin.c` gives the windows a backing store and asks for a repaint every second. That cured it.
- `clock.c` sets the clock back to 1 June 2006, so that no real dates get into the files.
- Two boxes come at every start: how the menus should look, with a tick to switch it off, and "Failed to launch help".
- F1 and the help do nothing.

Scripts are in `tools/`. `go` starts it, `stop` ends it, `nap` and `wake` hold it still between jobs. `k NAME WORDS` clicks and types, then fetches a picture. `js FILE` runs a script of `js.d/` through the program's own interface for programmers.

## The menus

A part: Файл, Редактор, Вид, Операции, Сервис, Окно, Справка. A sheet: Файл, Редактор, Выделить, Вид, Вставка, Инструменты, Сервис, Окно, Справка.

- **Файл** (File): Создать Ctrl+N, Открыть Ctrl+O, Закрыть, Сохранить Ctrl+S, Сохранить как, Предварительный просмотр, Печать (grey without a printer), Отправить, Свойства, Выход.
- **Вид** (View): Дерево построения (tree), Строка сообщений, Панели инструментов, Масштаб (zoom), Сдвинуть, Приблизить/отдалить, Показать все F9, Перестроить F5, Обновить изображение Ctrl+F9.
- **Операции** (part): Эскиз, Операция and Вырезать (each Выдавливания, Вращения, Кинематическая, По сечениям), Пространственные кривые, Поверхность, Ось, Плоскость, Линия разъема, Фаска, Скругление, Отверстие, Ребро жесткости, Уклон, Оболочка, Сечение, Массив элементов, Зеркальный массив. More below, not seen.
- **Вставка** (Insert): Вид, Вид с модели (Стандартные, Разрез/Сечение), Слой, Технические требования (Ввод, Размещение), Неуказанная шероховатость, Основная надпись, Локальная СК.
- **Инструменты** (Tools): Геометрия, Штриховка, Размеры, Обозначения, Ввод текста, Параметризация.
  - Геометрия: Точки, Вспомогательные прямые, Отрезки, Окружности, Дуги, Эллипсы, Непрерывный ввод объектов, Кривые, Ломаная, Фаски, Скругления, Прямоугольники, Многоугольник, Эквидистанты.
  - Размеры: Линейные (plain, from one base, chained, sharing a line, broken off, line to point), Диаметральный, Радиальные, Угловые, Размер высоты.
  - Обозначения: Шероховатость, База, Линия-выноска, Знаки, Обозначение позиций, Допуск формы, Линия разреза, Стрелка взгляда, Обозначение центра.
- **Редактор** (Edit): Отменить Ctrl+Z, Повторить, Вырезать, Копировать, Вставить, Удалить, Разбить, Выровнять по границе, Выделить все Ctrl+A, Сдвиг, Поворот, Масштабирование, Симметрия, Копия, Деформация, Разрушить, Создать объект Ctrl+Enter.
- **Сервис**: Подключить библиотеку, Объединить в макроэлемент, Изменить стиль, Состояния видов, Параметры текущего вида, Измерить, Калькулятор, Профили, Настройка интерфейса, Параметры, Вид приложения.

Pictures: `menus-4.png`, `menus-5.png`.

## The bar at the bottom

Every command puts its fields there. Bent arrow (45,723) makes the object, STOP (67,723) leaves, Auto makes it as soon as there is enough. Tabs under it: Параметры, Тонкая стенка (thin wall), Результат операции, Свойства.

## A part by hand

`rail-bracket.m3d`, 5 minutes 20 from the empty part to saving it. More than half of that was looking.

1. Click Плоскость XY in the tree, then Эскиз (229,111).
2. Непрерывный ввод объектов (15,458). Click the origin with the snap. Then double-click the field т2, type X, Tab, Y, Enter for each point. This was exact every time.
3. Эскиз again. Операции > Операция > Выдавливания, Расстояние 1, bent arrow. The net of the new shape is a good picture.
4. Click a flat face, Эскиз, circles with typed Центр and Радиус, Эскиз. Операции > Вырезать > Выдавливанием.
5. Rounding (15,324): click the edges, Радиус, bent arrow.
6. Right button on the name in the tree, Свойства детали: name, colour, material.

XY has Y up. On ZX, and faces parallel to it, the second direction is minus Z.

To change a step: right button on it, Редактировать элемент. From R10 to R20 took 10 seconds and looks very good.

To turn a part like on a turntable: Повернуть (613,85), click an upright edge, then drag in a circle round the middle of the view. The part turns by the same angle as the pointer, about that edge. In Ориентация (528,85), Изометрия YZX has Z up.

## A sheet from it

1. Файл > Создать > Чертеж. A4 upright, with frame.
2. Вставка > Вид с модели > Стандартные, pick the file. Outlines of three boxes follow the mouse. Tab Линии, switch on Невидимые линии (441,727). Click.
3. The title block fills itself: Rail bracket, Сталь 10 ГОСТ 1050-88, 0,23, 1:1.
4. Double-click a dashed frame to work in that view.
5. Sizes: set at (15,159), then straight (16,293), diameter (16,315), radius (16,337), angle (16,359), height (16,380). Point, point, place. Buttons beside Тип: along the points, level (576,727), upright (598,727).
6. Инструменты > Обозначения > Линия разреза: both ends, then the side. The section starts at once. Release its link in the bar (464,727), or it slides only up and down. Click to place.
7. Drag a view by its frame. The title А-А can be dragged alone.

After a change of the part, the views have a cross. Вид > Перестроить makes them new, the section too. The size R10 stayed R10 on an edge that was now R20.

With the part missing, a window asks: Заменить, Игнорировать, Отказ от чтения (replace, ignore, don't read). Игнорировать opens the sheet as it was.

## Marks by hand

- База: the surface, the foot, the end. The next letter comes by itself, in Russian letters.
- Линия-выноска: the target, the start of the shelf. The field Текст opens a window with five places for text.
- Допуск формы: click a place, Текст, then a small table. Tab Таблица adds columns. Tab Вставка, Спецзнак has the signs. Back in the bar, buttons add a leg with an arrow or a triangle.
- Неуказанная шероховатость: a window with three signs, and a box for the sign in brackets.
- Технические требования > Ввод: a text window that numbers the lines. Closing it asks to put them on the sheet.
- Основная надпись: type into the cells, bent arrow.
- Локальная СК: the origin, then a point on the X axis.

## Going wrong

| What | Why |
|---|---|
| "Ошибка записи файла" | the offered name is in Russian letters. Type a Latin one. Under Wine only, perhaps |
| "Некорректный символ в записи пути" | Save as takes a name, not a path. Open takes a path |
| Ctrl+A does nothing in the name field | End, then Shift+Home |
| F9 does nothing | after some windows. Use the menu, or click in the drawing first |
| A line follows the mouse and not the typed length | length and angle must both be typed. Typed X and Y are safer |
| A slanted size | the two points aren't level. Use the buttons beside Тип |
| Picture small after the window is made large | the first click in the tree puts it right |
| Double click on a step | renames it. Use the right button |
| A size is set before its button is pressed | the pointer came to the button quickly and the program was still redrawing. Rest half a second before the click |
| An old state of a part comes up | the program doesn't load a file again while one of that name is open. Open something else first |
| Crosses on a sheet though nothing changed | the part's file has another date, after copying for example. Вид > Перестроить |
| Black around the part after making the window large | Вид > Обновить изображение, or type the scale again |
| Minimise is beside maximise | look first; they move with the window |
| A script can not open parts | `Open` gave false for all parts. By hand they open |

## DXF

Файл > Открыть takes a `.dxf`. A window with five tabs asks where it should go. A line, a circle and a text came in at the right places as a new `.frw`.
