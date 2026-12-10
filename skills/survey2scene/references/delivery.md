# Image and delivery checks

## Preserve geometry

Choose a geometry reference, a style reference if needed, and the exact model revision. Match projection, crop, aspect ratio, camera, horizon and scene state. List the features to preserve by zone, including counts, lane directions, road endpoints, roof edges and landmarks. Use style references only for lighting, materials and color.

Superimpose the result on the reference at the same dimensions. Check geometry and occlusion before assessing appearance. A convincing render can still omit a roof row or shift a road. Keep illustrative lighting distinct from a computed sun study.

## Change only an agreed region

1. Fix the allowed area in advance, including any permitted shadow and transition band. Use an opaque, grayscale binary mask with both black (protected) and white (editable) pixels. Keep the original immutable.
2. Compare equal-size, single-frame 8-bit originals and edits in the same displayed orientation and with matching ICC profiles. Prefer lossless PNG. Re-encoding the full frame as JPEG can change protected pixels.
3. With Python 3 and Pillow installed, run `python scripts/check_edit_mask.py original.png edited.png mask.png` from the skill directory. The script reads the inputs locally and writes no images.
4. Require at least one changed pixel inside and zero outside. Exit 0 indicates this condition, 1 indicates an unchanged selection or a protected change, and 2 indicates invalid input. A reported box uses exclusive right and bottom bounds.
5. Review the edited geometry and intent separately. The check compares decoded RGBA pixels. It cannot verify the meaning of an edit, all image metadata or alignment to a 3D model. If inputs are missing, describe the limits of the visual comparison.

## Verify the delivered entry point

- Read the actual build and launch instructions. Check that referenced files, textures, fonts, terrain and any worker are present in the delivered tree. Verify from a clean copy without developer caches.
- Open through the intended entry. Inspect selected mode, layers, language and back navigation. If using URLs, preserve existing query parameters and fragments with the URL API. Test return, reopen and browser history restoration.
- Export a clean PNG and inspect its actual width, height, aspect ratio, camera and hidden UI. Agree on pixel dimensions for labels such as 2K and 4K. For example, a 16:9 delivery might request 2560 × 1440 and 3840 × 2160. Record the actual result after any fallback. Restore the viewport and controls even after a failed export.

## Select one offline route

| Delivery | What to verify |
| --- | --- |
| Hosted app with offline cache | Start from a supported secure origin. Prepare all routes and local assets. Confirm the intended worker and cache version, then close, disconnect and relaunch from the intended icon. Repeat after an update. |
| Self-contained HTML | Inline the permitted runtime, data and textures. Avoid external fetches, remote imports and sibling files. Open the actual file in the target viewer. Check that it executes local scripts and decodes the embedded data. |

On an iPad or other target device, inspect terrain, controls, menus, image export, language, return and re-entry after a disconnected cold start. Record device, OS, viewer, entry point and observed results. A manifest check or desktop simulation leaves real-device offline behavior unverified.
