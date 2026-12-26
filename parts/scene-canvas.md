# Scene canvas

A 3D viewport drawn by three.js, the one engine for every 3D scene. It shows the app's objects on a ground grid, in the theme's colors, and keeps them in step with the app's data by id. A click picks an object, and a click on nothing clears the selection. The selected object has a box. With the move, rotate or scale tool, it also has three.js's handles in world or local space, which snap on request.

A drag on a handle tells the app on every frame and once at its end. A drag elsewhere turns the camera, a right drag pans and the wheel zooms. The canvas draws only when something changes, and on every frame while playing.

The bars over it are viewport-overlay, with transform-tools, transform-space and axis-gizmo in them. These follow the canvas when they have no value of their own. This is sokkel-ui's SceneCanvas, in the scene add-on. The structured spec is [`scene-canvas.json`](scene-canvas.json).

Sources: sokkel-ui `packages/scene/src/SceneCanvas.tsx`, `packages/scene/src/SceneCanvas.shared.ts`, `packages/scene/src/engine.ts`, `packages/scene/src/context.ts`, `src/stories/scene/SceneCanvas.stories.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| viewport | The canvas's box. It fills its container, its ground is the canvas color, and its corners are square. It takes the focus (an application region named by the label word), and draws the focus ring inside on keyboard focus. A press on it focuses it. |
| scene | The three.js drawing, which fills the viewport. The objects are lit from above, on the ground grid, under fog in the ground's color far off. |
| grid | The ground: 40 by 40 lines, one unit apart, in border-strong at 45 percent. The X axis is along it in axis-x, and the Z axis in axis-z. It is hidden with grid off. |
| object | One of the app's objects. It is a primitive, a mesh that the app gives, or a group of shapes. A primitive (box, sphere, cylinder, cone, plane, torus) is at unit size, sized by its scale. Each object is in its CSS color (muted-foreground by default), flat shaded. |
| outline | The selected object's bounding box, drawn as lines in primary. |
| handles | three.js's TransformControls on the selected object while the tool is move, rotate or scale. They are arrows and planes, rings, or boxes, with X, Y and Z in axis-x, axis-y and axis-z. The handle under the pointer or in a drag is in warning. They are for the pointer only: they take no keys, and the keyboard edits the transform in the app's inspector. |
| viewRing | The rotate tool's ring about the line of sight, outside the three axis rings (three.js's E). A press on it turns the object about the line from the camera. It is in warning at a quarter, and in opaque warning under the pointer or in a drag. |
| freeRing | The rotate tool's outline of the sphere that the axis rings lie on (three.js's XYZE). A press inside it turns the object freely. It is in muted-foreground, and in warning under the pointer or in a drag. |
| announcer | A polite live region that is not seen. It gives the name of the object that an arrow key picked. |
| overlays | The bars over the viewport (its children). Each is a viewport-overlay above the scene, and takes presses only where it draws. |
| message | In the place of the scene when it cannot draw. Where the platform cannot draw 3D (the browser has no WebGL), it is the unavailable word. Where the scene did not load, it is the failed word with a retry button. This is the engine on the web, and the app's scene where the engine is compiled in. The message is centered, in muted-foreground at text.sm. The overlays are not drawn then. |
| spinner | Centered while the scene loads (three.js on the web, the app's scene where the engine is compiled in). It is named by the loading word. |

## Options

- `objects`: The scene as the app keeps it: { id, name, kind, position?, rotation? (degrees, X then Y then Z), scale?, color?, mesh? ({ positions, indices? }), children? (shapes of a group) }.
  - The canvas keeps it in step by id. A new id adds an object, and a missing one removes it.
  - A changed kind, color, mesh or children rebuilds the object, and a changed transform moves it.
- `selected`: The id of the selected object, or null, when the app keeps it, with onSelectedChange.
- `defaultSelected`, default `null`: The selection at the start, when selected is not given.
- `onSelectedChange`: Tells the app when a click or an arrow key picks an object (its id). It also tells the app of a click on nothing (null), and when Esc clears the selection.
- `onInspect`: Tells the app when Enter is pressed on the selected object, with its id. There, an app gives the object to its inspector, and moves the focus to the fields that edit its transform. The reason is that the handles take no keys.
- `tool` (`select`, `move`, `rotate`, `scale`, `rect`): What a press does on the selected object. select draws no handles; move, rotate and scale draw three.js's handles; rect draws none.
- `defaultTool` (`select`, `move`, `rotate`, `scale`, `rect`), default `"move"`: The tool at the start, when tool is not given.
- `onToolChange`: Tells the app when Q, W, E or R picks a tool, and when a transform-tools inside picks one.
- `space` (`world`, `local`): The axes that the handles use: the world's, or the object's own.
- `defaultSpace` (`world`, `local`), default `"world"`: The space at the start, when space is not given.
- `onSpaceChange`: Tells the app when a transform-space inside switches the space.
- `view` (`persp`, `top`, `bottom`, `front`, `back`, `right`, `left`): The view: persp, or down an axis. When an axis's view is set, the camera turns to look down it from the same distance, over 320 ms (at once with reduced motion).
- `defaultView` (`persp`, `top`, `bottom`, `front`, `back`, `right`, `left`), default `"persp"`: The view at the start, when view is not given.
- `onViewChange`: Tells the app when an axis-gizmo inside looks down an axis, and when a person turns the camera off it (persp).
- `defaultCamera`: Where the camera starts, read once: { position, target, fov? (degrees, 42 by default) }. Without it, the camera is at (15, 11, 17) and looks at the origin.
- `snap`, default `false`: Snaps the handles to snapSteps.
- `snapSteps`: The snap steps: { move? (units, 0.5), rotate? (degrees, 15), scale? (0.1) }.
- `onTransformChange`: Tells the app that a handle moved an object, (id, { position, rotation, scale }), on every frame of the drag.
- `onTransformCommit`: Tells the app, once, that a drag that changed its object ended, with the same arguments. Undo and saving attach here.
- `playing`, default `false`: Draws every frame, and calls onFrame before each, instead of only when something changed.
- `onFrame`: Called on each frame while playing, with the seconds since the frame before.
- `grid`, default `true`: Draws the ground grid with the X and Z axes on it.
- `ref`: A handle with frame(), which brings the selected object, or the whole scene, into view, as F does.
- `children`: The bars over the viewport, each a viewport-overlay.

Layout: gridLines `40`, clickSlop `4`, flyDuration `320`.

## States

- rest: The scene, with nothing selected.
- selected: An object is selected. It has its outline in primary, and its handles with a handle tool. Reached by a click, an arrow key in the focused viewport, selected or defaultSelected.
- dragging: A handle is dragged. The camera does not move, and onTransformChange tells the app on every frame.
- playing: It draws every frame.
- loading: The scene loads: the spinner.
  - On the web, three.js loads by a dynamic import.
  - A renderer whose engine is compiled in has nothing to load inside the canvas. There, the state is the app's, set while its meshes or its scene from a file or a server load (sokkel-egui's proposal f88).
  - Reached by the first canvas drawn on the web, until the engine has loaded. Where the engine is compiled in, the app says that its scene loads.
- unavailable: There is no WebGL. The unavailable message is in the place of the scene, and the canvas never throws.
- failed: The scene did not load. The failed message shows with a retry button, which asks again.
  - On the web, three.js did not load.
  - Where the engine is compiled in, the app's scene did not load: the app says so and gets the retry (f88).
  - Reached by a failed import of the engine on the web. Where the engine is compiled in, the app says that its scene failed.
- focus: Keyboard focus on the viewport: the focus ring. The keys below work, and the arrows pick the objects in turn.

## Paints

- viewport at rest: ground `canvas`.
- viewport at focus: ring `ring`, `focus-ring-width` wide, `focus-ring-offset` in, inside the viewport.
- grid at rest: rule `border-strong`. At 45 percent; the X axis in axis-x and the Z axis in axis-z, opaque.
- outline at rest: edge `primary`.
- handles at rest: ink `axis-x`. X is in axis-x, Y in axis-y and Z in axis-z. The handle under the pointer or in a drag is in warning.
- viewRing at rest: ink `warning/25`. Opaque warning under the pointer or in a drag, as three.js's activeTransparent material draws it (sokkel-egui's proposal f89).
- freeRing at rest: ink `muted-foreground`. Warning under the pointer or in a drag (f89).
- message at rest: ink `muted-foreground`, text `text.sm`.

## Keyboard

- Q (the viewport has focus): Picks the select tool.
- W (the viewport has focus): Picks the move tool.
- E (the viewport has focus): Picks the rotate tool.
- R (the viewport has focus): Picks the scale tool.
- F (the viewport has focus): Frames the selected object, or the whole scene when nothing is selected, from the camera's side.
- Escape (the viewport has focus): Clears the selection.
- Tab: Reaches the viewport, which is one stop. The bars inside it come after.
- ArrowRight, ArrowDown (the viewport has focus): Picks the next object in the order of objects (the hierarchy's), and selects it as a click does. It wraps from the last to the first, and picks the first when nothing is selected. A screen reader reads the picked object's name politely (`cycleObject` and `cycleStep` in `SceneCanvas.shared.ts`, the live region in `SceneCanvas.tsx`).
- ArrowLeft, ArrowUp (the viewport has focus): Picks the object before. It wraps from the first to the last, and picks the last when nothing is selected. A screen reader reads its name politely.
- Enter (the viewport has focus and an object is selected): Gives the selected object to `onInspect`, where the app's inspector takes it, as it takes a selection there. Its transform is edited in the inspector's fields, which take keys.
- Click: Picks the object under the pointer, or clears the selection when it is on nothing. A press on a handle goes to the handle.
- Drag: On a handle, moves, rotates or scales the object. Elsewhere, turns the camera about its target. A right drag pans, and the wheel zooms. The handles are for the pointer only: from the keyboard, a transform is edited in the inspector's fields (Enter).

## Words

`label` 3D viewport (`sceneCanvas.label`), `loading` Loading the 3D view (`sceneCanvas.loading`), `unavailable` This view cannot draw the scene. (`sceneCanvas.unavailable`), `failed` The 3D view could not be loaded. (`sceneCanvas.failed`), `retry` Try again (`sceneCanvas.retry`).

## In cells

The frame, not the scene. The viewport fills its box on `canvas`, with square corners. When it is
ready, the whole box is the app's. The app gets its cells and the pointer in them, as it does for a
picture (principle 21), with the overlays over it. Keyboard focus is `focus-ring-start` and
`focus-ring-end` in its first and last columns on every row.

Loading is `spinner` and the loading word, centered. Unavailable is its words, wrapped and centered.
Failed is its words, a blank row, then Try again (`rotate-cw`), which takes the stop. There are no
overlays while it is not ready. The keys are the spec's, and the status line shows the picked
object's name. The grid, the outline, the handles (with the view ring and the free ring) and the
camera are the app's (proposal c56).

## In sokkel-ui only

- three.js is used directly, without react-three-fiber. A dynamic import loads it the first time that a canvas is drawn; loadSceneEngine fetches it ahead.
- Colors are read from the tokens where the canvas is, by painting each on a pixel. They are read again when the document's class, data-theme or style changes, or when the scheme does.
- The keys work only when the viewport itself has the focus, not a bar inside it, and not while Cmd, Ctrl or Alt is held.
- The rotate tool's free ring is three.js's own gray (#787878), which TransformControls.setColors does not reach. It is in the place of freeRing's muted-foreground, and a reader sees the same gray outline (proposal f89).

## Where each renderer stands

- sokkel-egui, as of 4b5ff68: built. SceneCanvas is in the add-on crate sokkel-egui-scene.
  - It is drawn on wgpu through egui-wgpu's paint callback (one engine, as the web's three.js).
  - It draws the web's primitives (box, sphere, cylinder, cone, plane, torus), meshes that the app
    gives as triangles, and groups, in CSS or token colors. They are shaded under a hemisphere light
    and a sun with the specular of three's standard material (roughness 0.8), with fog in the canvas
    color.
  - The grid has the X and Z axes (grid).
  - A click picks within 4px, and Escape clears the selection. The arrows pick the objects in turn
    and wrap, and a polite live region gives each name. Enter gives the selected object to the app's
    inspector (inspect).
  - A drag orbits, a right drag pans, the wheel and a pinch zoom, and a middle drag dollies. A named
    view flies the camera there (instantly with reduced motion, the app's or the system's), and any
    camera move reports perspective. F frames the selection or the whole scene (SceneCanvas::frame
    for the app).
  - The selected object's box is in primary.
  - The move, rotate and scale handles are as three.js's TransformControls draws them, and the
    rotate tool has its view ring and its free turn. The handles snap (snap, snapSteps) in world or
    local space, with a change on every frame and one commit when the drag ends. Q, W, E and R pick
    the tool.
  - While playing, it reports the seconds of each frame; otherwise it redraws only when the picture
    changes.
  - The bars drawn in it follow it as the web's context does.
  - The app calls install with its wgpu render state once. Without it, the unavailable word is in
    the place of the scene.
  - The engine is compiled in, so nothing loads inside the canvas, and the app gives the state of
    its scene (status). SceneStatus::Loading draws the spinner over the scene, named by the loading
    word. SceneStatus::Failed draws the failed word and Try again in the place of the scene. The
    bars are then not drawn, and the press is reported as retry. sokkel-tui's canvas gets its state
    in the same way (sokkel-egui's proposal f88).
  - The handles are drawn with egui's painter over the scene, as three draws its gizmo over the
    depth buffer. The rotate tool's view ring is in warning at a quarter and its free ring in
    muted-foreground, as viewRing and freeRing paint them (proposal f89).
- sokkel-tui, as of f6995f7: built.
  - As its cells note reads it (c56), its frame is on canvas with square corners.
  - When it is ready, the app gets the whole box and the pointer in it (SceneCanvas::scene_area,
    CanvasEvent::Pointer), with the overlays over it.
  - Loading has the spinner and its word, unavailable is in the spec's words, and failed has Try
    again, which takes the stop.
  - Keyboard focus is focus-ring-start and focus-ring-end in its first and last columns (none by a
    press, reverse video without color).
  - There are no overlays while it is not ready.
  - It has the spec's keys: Q, W, E and R, F, Escape, Enter, and the arrows with the picked name
    in the status line.
  - The scene, its grid, outline and handles and the camera are the app's in cells.
- sokkel-gpui, as of e224d77: built. The scene is drawn off screen by a wgpu device of the crate's
  own and painted as a picture. The mouse, the wheel, a trackpad's pinch and the keys turn the
  camera; a finger does not.
