# A neutral 3D viewer

Follow the existing project's stack and interaction patterns. For a new WebGL viewer, TypeScript and Three.js are one option. Keep measurement geometry, appearance settings and camera presets separate.

## Layout

- Fill the viewport with the scene. Keep the main entrance and center clear. Use a short site alias, an overview and two or three useful viewpoints. Put secondary views in an accessible menu.
- Group reference comparison, north reset, zoom and clean image export together. Reset to geographic north only when known. Preserve target and scale when changing bearing.
- Keep layer and time controls near the bottom. Show an existing/proposed switch only when both layers exist. Mark the active state with text as well as color. Show metrics only when the brief requires them and reconcile them with the visible scenario.
- Provide a compact sources panel with dates, coordinate basis, uncertainty and required credits. Keep credits readable in exported material where required.
- Start with an unbranded interface. Optional theme tokens may control surface, text, focus and accent. For example, use a light surface `#F7F8FA`, dark text `#182737` and teal accent `#09695F`. Use a local logo only if supplied for that use. Collapse its space when absent. Avoid remote fonts and trackers.

## Interaction

Preserve orbit, pan and zoom. Provide a predictable reset and a switch to superimpose reference imagery in the same projection. Use actual ground height for pedestrian views. Verify that the camera stays on the correct deck at crossings and that near clipping preserves nearby geometry.

Make all controls reachable by touch and keyboard. Give icon buttons accessible names, visible focus and a clear pressed state. Let Escape dismiss an open menu. On small displays respect safe areas, group secondary actions and keep the view usable in landscape and portrait.

For sunlight, label the date, local time and time zone. Keep a reproducible neutral lighting preset for comparing geometry. If a presentation preset changes fog, exposure or sky, keep the same camera and make the lighting mode clear.

## Performance

Measure on the target device before increasing detail. Start with instancing for repeated assets, a capped pixel ratio and a limited shadow budget. Reduce texture size, live lights, reflections and UI blur when necessary. Check legibility of markings after each change. Keep the original high-resolution source for measurement. Test resize, orientation changes, suspend/resume and WebGL context recovery when those paths are available.
