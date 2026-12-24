# Scene canvas

A 3D viewport drawn by three.js, the one engine for every 3D scene: the app's objects on a ground grid, kept in step with the app's data by id, in the theme's colors. A click picks an object and a click on nothing clears the selection; the selected object wears a box and, with the move, rotate or scale tool, three.js's handles in world or local space, snapping on request. A drag on a handle tells the app on every frame and once at its end; a drag elsewhere turns the camera, a right drag pans and the wheel zooms. It draws only when something changes, and every frame while playing. The bars over it are viewport-overlay, with transform-tools, transform-space and axis-gizmo in them, which follow the canvas when given no value of their own. sokkel-ui's SceneCanvas, in the scene add-on. The structured spec is [`scene-canvas.json`](scene-canvas.json).

Sources: sokkel-ui `packages/scene/src/SceneCanvas.tsx`, `packages/scene/src/SceneCanvas.shared.ts`, `packages/scene/src/engine.ts`, `packages/scene/src/context.ts`, `src/stories/scene/SceneCanvas.stories.tsx`.

## Anatomy

| Piece | What it is |
|---|---|
| viewport | The canvas's box: it fills its container, its ground the canvas color, its corners square. It takes focus (an application region named by the label word) and draws the focus ring inside on keyboard focus; a press on it focuses it. |
| scene | The three.js drawing filling the viewport: the objects lit from above, on the ground grid, under fog in the ground's color far off. |
| grid | The ground: 40 by 40 lines a unit apart in border-strong at 45 percent, with the X axis along it in axis-x and the Z axis in axis-z. Hidden with grid off. |
| object | One of the app's objects: a primitive at unit size (box, sphere, cylinder, cone, plane, torus) sized by its scale, a mesh the app gives, or a group of shapes, each in its CSS color (muted-foreground by default), flat shaded. |
| outline | The selected object's bounding box, drawn as lines in primary. |
| handles | three.js's TransformControls on the selected object while the tool is move, rotate or scale: arrows and planes, rings, or boxes, X, Y and Z in axis-x, axis-y and axis-z, the handle under the pointer or in a drag in warning. Pointer only: they take no keys, and the keyboard edits the transform in the app's inspector. |
| viewRing | The rotate tool's ring about the line of sight, outside the three axis rings (three.js's E): a press on it turns the object about the line from the camera, in warning at a quarter, opaque warning under the pointer or in a drag. |
| freeRing | The rotate tool's outline of the sphere the axis rings lie on (three.js's XYZE): a press inside it turns the object freely, in muted-foreground, warning under the pointer or in a drag. |
| announcer | A polite live region, unseen: says the name of the object an arrow key picked. |
| overlays | The bars over the viewport (its children), each a viewport-overlay, standing above the scene and taking presses only where they draw. |
| message | In place of the scene when it cannot draw: the unavailable word where the platform cannot draw 3D (the browser has no WebGL), or the failed word with a retry button where the scene did not load (the engine on the web, the app's scene where the engine is compiled in); centered, in muted-foreground at text.sm. The overlays are not drawn then. |
| spinner | Centered while the scene loads (three.js on the web, the app's scene where the engine is compiled in), named by the loading word. |

## Options

- `objects`: The scene as the app holds it: { id, name, kind, position?, rotation? (degrees, X then Y then Z), scale?, color?, mesh? ({ positions, indices? }), children? (shapes of a group) }. Kept in step by id: a new id adds an object, a missing one removes it, a changed kind, color, mesh or children rebuilds it, and a changed transform moves it.
- `selected`: The id of the selected object, or null, held from outside with onSelectedChange.
- `defaultSelected`, default `null`: The selection at the start when selected is not given.
- `onSelectedChange`: Hears a click or an arrow key pick an object (its id), a click on nothing (null), and Esc drop the selection.
- `onInspect`: Hears Enter on the selected object, with its id: where an app hands it to its inspector, moving focus to the fields that edit its transform, since the handles take no keys.
- `tool` (`select`, `move`, `rotate`, `scale`, `rect`): What a press does on the selected object: select draws no handles; move, rotate and scale draw three.js's handles; rect draws none.
- `defaultTool` (`select`, `move`, `rotate`, `scale`, `rect`), default `"move"`: The tool at the start when tool is not given.
- `onToolChange`: Hears Q, W, E or R pick a tool, and a transform-tools inside pick one.
- `space` (`world`, `local`): The axes the handles use: the world's, or the object's own.
- `defaultSpace` (`world`, `local`), default `"world"`: The space at the start when space is not given.
- `onSpaceChange`: Hears a transform-space inside switch the space.
- `view` (`persp`, `top`, `bottom`, `front`, `back`, `right`, `left`): The view: persp, or down an axis. Setting an axis's view turns the camera to look down it from the same distance, over 320 ms (at once with reduced motion).
- `defaultView` (`persp`, `top`, `bottom`, `front`, `back`, `right`, `left`), default `"persp"`: The view at the start when view is not given.
- `onViewChange`: Hears an axis-gizmo inside look down an axis, and a person turning the camera off it (persp).
- `defaultCamera`: Where the camera starts, read once: { position, target, fov? (degrees, 42 by default) }; (15, 11, 17) looking at the origin without it.
- `snap`, default `false`: Snaps the handles to snapSteps.
- `snapSteps`: The snap steps: { move? (units, 0.5), rotate? (degrees, 15), scale? (0.1) }.
- `onTransformChange`: Hears an object moved by a handle, (id, { position, rotation, scale }), on every frame of the drag.
- `onTransformCommit`: Hears a drag end that changed its object, once, with the same arguments: where undo and saving attach.
- `playing`, default `false`: Draws every frame, calling onFrame before each, rather than only when something changed.
- `onFrame`: Hears each frame while playing, with the seconds since the one before.
- `grid`, default `true`: Draws the ground grid with the X and Z axes on it.
- `ref`: A handle with frame(): brings the selected object, or the whole scene, into view, as F does.
- `children`: The bars over the viewport, each a viewport-overlay.

Layout: gridLines `40`, clickSlop `4`, flyDuration `320`.

## States

- rest: The scene, nothing selected.
- selected: An object selected: its outline in primary, and its handles with a handle tool. Reached by a click, an arrow key in the focused viewport, selected or defaultSelected.
- dragging: A handle being dragged: the camera holds still and the app hears onTransformChange on every frame.
- playing: Drawing every frame.
- loading: The scene loading: the spinner. On the web three.js loads by a dynamic import; a renderer whose engine is compiled in has nothing to load inside the canvas, and the state is the app's, set while its meshes or its scene from a file or a server load (sokkel-egui's proposal f88). Reached by the first canvas drawn on the web, until the engine has loaded; where the engine is compiled in, the app saying its scene loads.
- unavailable: No WebGL: the unavailable message in place of the scene; it never throws.
- failed: The scene did not load: the failed message and a retry button, which asks again. On the web, three.js did not load; where the engine is compiled in, the app's scene did not, the app saying so and hearing the retry (f88). Reached by the engine's import failing on the web; where the engine is compiled in, the app saying its scene failed.
- focus: Keyboard focus on the viewport: the focus ring; the keys below work, the arrows picking the objects in turn.

## Paints

- viewport at rest: ground `canvas`.
- viewport at focus: ring `ring`, `focus-ring-width` wide, `focus-ring-offset` in, inside the viewport.
- grid at rest: rule `border-strong`. At 45 percent; the X axis in axis-x and the Z axis in axis-z, opaque.
- outline at rest: edge `primary`.
- handles at rest: ink `axis-x`. X in axis-x, Y in axis-y, Z in axis-z; the handle under the pointer or dragged in warning.
- viewRing at rest: ink `warning/25`. Opaque warning under the pointer or in a drag, as three.js's activeTransparent material draws it (sokkel-egui's proposal f89).
- freeRing at rest: ink `muted-foreground`. Warning under the pointer or in a drag (f89).
- message at rest: ink `muted-foreground`, text `text.sm`.

## Keyboard

- Q (the viewport has focus): Picks the select tool.
- W (the viewport has focus): Picks the move tool.
- E (the viewport has focus): Picks the rotate tool.
- R (the viewport has focus): Picks the scale tool.
- F (the viewport has focus): Frames the selected object, or the whole scene with none, from the camera's side.
- Escape (the viewport has focus): Drops the selection.
- Tab: Reaches the viewport, one stop; the bars inside it come after.
- ArrowRight, ArrowDown (the viewport has focus): Picks the next object in the order of objects (the hierarchy's), through the selection as a click does, wrapping from the last to the first, and the first with nothing selected; the picked object's name is said politely (`cycleObject` and `cycleStep` in `SceneCanvas.shared.ts`, the live region in `SceneCanvas.tsx`).
- ArrowLeft, ArrowUp (the viewport has focus): Picks the object before, wrapping from the first to the last, and the last with nothing selected; its name is said politely.
- Enter (the viewport has focus and an object is selected): Hands the selected object to `onInspect`, where the app's inspector takes it, as a selection there does: its transform is edited in the inspector's fields, which take keys.
- Click: Picks the object under the pointer, or clears the selection on nothing; a press on a handle goes to the handle.
- Drag: On a handle, moves, rotates or scales the object; elsewhere turns the camera about its target. A right drag pans, the wheel zooms. The handles are pointer only: from the keyboard a transform is edited in the inspector's fields (Enter).

## Words

`label` 3D viewport (`sceneCanvas.label`), `loading` Loading the 3D view (`sceneCanvas.loading`), `unavailable` This view cannot draw the scene. (`sceneCanvas.unavailable`), `failed` The 3D view could not be loaded. (`sceneCanvas.failed`), `retry` Try again (`sceneCanvas.retry`).

## In cells

The frame, not the scene: the viewport fills its box on `canvas`, corners square, and ready, the
whole box is the app's, its cells and the pointer in them handed to the app as a picture is
(principle 21), with the overlays over it. Keyboard focus is `focus-ring-start` and `focus-ring-end`
in its first and last columns on every row. Loading is `spinner` and the loading word centered;
unavailable its words wrapped and centered; failed its words, a blank row, then Try again
(`rotate-cw`), which takes the stop. No overlays while it is not ready. The keys are the spec's, the
picked object's name said in the status line. The grid, the outline, the handles (the view ring and
the free ring with them) and the camera are the app's (proposal c56).

## In sokkel-ui only

- three.js is used directly, without react-three-fiber, and loaded by a dynamic import the first time a canvas is drawn; loadSceneEngine fetches it ahead.
- Colors are read from the tokens where the canvas stands, by painting each on a pixel, and read again when the document's class, data-theme or style changes or the scheme does.
- The keys answer only when the viewport itself has focus, not a bar inside it, and not with Cmd, Ctrl or Alt held.
- The rotate tool's free ring is three.js's own gray (#787878), which TransformControls.setColors does not reach; it stands where freeRing's muted-foreground stands, a gray outline a reader sees the same (proposal f89).

## Where each renderer stands

- sokkel-egui, as of 4b5ff68: built. SceneCanvas is in the add-on crate sokkel-egui-scene, drawn on
  wgpu through egui-wgpu's paint callback (one engine, as the web's three.js): the web's primitives
  (box, sphere, cylinder, cone, plane, torus), meshes the app gives as triangles and groups, in CSS
  or token colors, shaded under a hemisphere light and a sun with three's standard material's
  specular (roughness 0.8), fog in the canvas color; the grid with the X and Z axes (grid); a click
  picks within 4px, Escape drops the selection; the arrows pick the objects in turn, wrapping, each
  name said in a polite live region; Enter hands the selected object to the app's inspector
  (inspect); a drag orbits, a right drag pans, the wheel and a pinch zoom, a middle drag dollies; a
  named view flies the camera there (instantly with reduced motion, the app's or the system's) and
  any camera move reports perspective; F frames the selection or the whole scene (SceneCanvas::frame
  for the app); the selected object's box in primary; move, rotate and scale handles as three.js's
  TransformControls draws them, the rotate tool with its view ring and its free turn, with snapping
  (snap, snapSteps) in world or local space, a change on every frame and one commit when the drag
  ends; Q, W, E and R pick the tool; playing reports each frame's seconds, and otherwise it redraws
  only when the picture changes; the bars drawn in it follow it as the web's context does. The app
  calls install with its wgpu render state once; without it the unavailable word stands in place of
  the scene. The engine is compiled in, so nothing loads inside the canvas: the app says where its
  scene stands (status: SceneStatus::Loading draws the spinner over the scene named by the loading
  word, SceneStatus::Failed the failed word and Try again in place of it, the bars not drawn, the
  press told as retry), as sokkel-tui's canvas is told (sokkel-egui's proposal f88). The handles are
  drawn with egui's painter over the scene, as three draws its gizmo over the depth buffer; the
  rotate tool's view ring in warning at a quarter and its free ring in muted-foreground, as viewRing
  and freeRing paint them (proposal f89).
- sokkel-tui, as of f6995f7: built. As its cells note reads it (c56): its frame on canvas, corners
  square; ready, the whole box and the pointer in it handed to the app (SceneCanvas::scene_area,
  CanvasEvent::Pointer), the overlays over it; loading with the spinner and its word, unavailable in
  the spec's words, failed with Try again taking the stop; keyboard focus as focus-ring-start and
  focus-ring-end in its first and last columns (none by a press, reverse video without color); no
  overlays while not ready; the spec's keys (Q, W, E and R, F, Escape, the arrows with the picked
  name said in the status line, Enter). The scene, its grid, outline and handles and the camera are
  the app's in cells.
- sokkel-gpui, as of 07075b4: partial. The object picked, said: gpui has no live region: the words
  stand on an element of the status role, which a screen reader does not say by itself. The scene is
  drawn off screen by a wgpu device of the crate's own and painted as a picture. The mouse, the
  wheel, a trackpad's pinch and the keys turn the camera; a finger does not.
