---
name: survey2scene
description: Reconstruct or audit real sites in 3D from aerial photos, orthophotos, cadastral maps, CAD, point clouds and elevation data. Use for existing conditions, terrain, industrial roofs, streets, grade-separated roads, georeferenced textures, fixed-camera reviews and offline 3D viewers. Also use for 实景复刻、环境复刻、航拍配准、现状建模 and 三维场地复核.
---

# Survey2Scene

Reconstruct the site at the requested date and level of detail. Respond in the user's language. Use the project's existing tools, coordinates and conventions where possible.

## 1. Define the task

- Identify the site from the supplied boundary, address or landmarks. Resolve ambiguous locations before acquiring data. Mark the detailed area, surrounding context and camera extent separately.
- Honor the requested stage. For a review, return findings and leave the project unchanged. If the user wants to check a 2D plan first, deliver that plan and wait at the agreed checkpoint.
- Default to existing conditions. Keep proposed works in a separate layer with a clear switch. Preserve the user's selected revision and display mode for any render or local change.
- Set the smallest feature that matters for this task. A roof survey and a district overview need different evidence. Record unresolved questions that affect the result.

## 2. Assemble evidence

Use [source selection](references/sources.md) to inventory local files, look for missing coverage and check the terms for each intended use. Inspect originals at native resolution. Match stable landmarks across views before tracing.

Record the source, capture date, retrieval date, coverage, units, coordinate and height references, permitted use and attribution. Distinguish observed, inferred, simplified and unknown features. Resolve conflicts per feature and date. Keep original inputs separate from cleaned display assets.

Use [registration and checks](references/registration.md) for terrain, image alignment and measured accuracy. Work in a common metric frame. Keep independent checkpoints out of the fit. If only a screenshot is available, state what can be estimated from it and leave unsupported dimensions open.

## 3. Build the scene in layers

1. Establish terrain, drainage breaks and road levels. Preserve openings at crossings. Set the ground contact of each building before placing roofs or equipment.
2. Reconstruct footprints, eaves, ridges, roof planes, entrances and façades. Apply [building and site checks](references/buildings.md) to layered roofs, industrial yards, residential blocks and close views.
3. Trace road edges and paths across the visible boundary. Use [transport checks](references/transport.md) for travel direction, service areas, railways, bridges and stacked routes.
4. Add fences, curbs, trees and existing furniture from evidence. Check for false trees on roofs and decks. Add people or vehicles for scale only when appropriate and distinguish illustrative objects from observations.
5. Repair duplicate shadows, vehicles and roof edges only on a display copy. Retain a record of each repaired region and a way to compare with the source. Blend distant terrain and vegetation at the display edge without hiding missing evidence in the focus area.
6. For a sun study, use the site position, true north, date, time zone and daylight-saving offset. Distinguish calculated sunlight from a presentation lighting preset. With a local-only grid, use illustrative lighting until orientation and location are known.

## 4. Verify with repeatable views

Save the scenario, visible layers, camera position, target, up vector, projection, field of view or orthographic extent, viewport size and time. Reuse them before and after changes. Select views according to the task.

| View | Inspect |
| --- | --- |
| North-up plan | Superimpose the source image and check footprints, boundaries, gates, road endpoints and alignment at the corners. |
| Matched oblique | Check roof lines, equipment bases, heights, façade openings and occlusion against the corresponding photo. |
| Driver or pedestrian | Follow the route through the first decision point. Inspect signs, barriers, surface changes and sightlines. |
| Local detail | Inspect roof seams, bridge undersides, clipping, floating objects and duplicate texture features. |

After a footprint change, recheck attached elements. After road edits, trace the full route again. When only part of an image may change, fix the mask before editing and follow the [image checks](references/delivery.md).

## 5. Deliver and report

For an interactive scene use the [viewer guide](references/viewer.md). For screenshots, portable HTML or offline delivery follow the [delivery checks](references/delivery.md). Use the optional [checkpoint calculator](scripts/check_points.py) or [edit mask checker](scripts/check_edit_mask.py) when their inputs are available.

Summarize the target date, scope, sources, verified views, largest residuals, unresolved features and next field measurements. For each material issue give the location, evidence, effect, proposed correction and recheck status. Separate static inspection, runtime observation and device tests. State which were actually performed.
