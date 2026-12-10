# Choosing evidence

Start with the supplied files. Inspect units, timestamps, geographic coverage and the original image dimensions. Keep a short record in the project, using aliases in any public report.

| Question | First choice | Cross-check |
| --- | --- | --- |
| Where are the boundaries? | Surveyed linework or cadastral polygons | Compare fences, hedges, annotations and the visible site separately. |
| What is on the ground? | Dated orthophoto and ground points | Check road markings, curb returns, footpaths and tree bases in oblique views. |
| What is the height? | Level survey, classified point cloud or terrain model | Compare surface elevations on unobstructed areas. Confirm the vertical datum. |
| What shape is the roof? | Roof breaklines, building solids or dense surface points | Inspect nadir and oblique photos for parapets, lower wings and equipment. |
| What can a pedestrian see? | Street-level photos and measured openings | Check door recesses, underside heights and sightlines from the same direction. |

For each source record the provider or alias, dataset/layer, acquisition and access dates, horizontal and vertical references, units, footprint, sampling, limitations and attribution. Mark unknown values. Keep access tokens and signed URLs out of reports and source control.

## Finding public coverage

For Germany, start at [Geoportal.de](https://www.geoportal.de/) or the relevant state survey portal. [Geobasis NRW Open Data](https://www.bezreg-koeln.nrw.de/geobasis-nrw/open-data) is one regional example. Search the local catalogue by product type and check availability for the target date and area.

| Search term | Use |
| --- | --- |
| DOP, TrueDOP | Orthophotos for paving, footprints and context. Inspect roof displacement at tall edges. |
| DGM | Bare-earth elevations. Verify missing or interpolated ground beneath bridges. |
| DOM | Surface elevations including roofs and trees. Compare with ground in the same datum. |
| LoD2, 3D-Gebäudemodelle | Building shells and generalized roof forms. Check missing additions against dated images. |
| ALKIS, Flurstücke | Parcel information where available. Record geometry area and registered area separately. |

For other regions, use municipal or national imagery, terrain, cadastral and building catalogues for the same questions. Check each service's metadata, supported coordinate systems, axis order, maximum tile size, acquisition dates, coverage and reuse conditions. Request only the required area. Verify adjacent tiles meet at common edges. Keep a reproducible description of the request without credentials.

## Working from local inputs

- For CAD, inspect model units, drawing scale, both local axes, external references and any survey tie points. A drawing origin alone cannot establish global position.
- For a point cloud, verify scale and class meanings. Inspect ground and surface slices across a known building. Flag interpolated areas, reflective voids and missing returns.
- For a drone flight, preserve originals. Check lens corrections, coverage shared by adjacent frames and capture dates. Use surveyed control or a documented orthomosaic for metric registration. Treat camera GPS as a starting hint.
- For a mesh, verify vertical alignment, texture date and whether bridges or cars are already baked in. Mask only the corresponding display region if replacing them.
- If coverage is missing, use known lengths and features visible in several views. Keep estimates separate from measurements. If the evidence cannot support the requested precision, show the uncertainty and identify the smallest extra observation that would resolve it.

## Sharing a result

Keep private evidence in the user's project. For public examples prefer invented coordinates, geometry and names. Review visible signage, addresses, filenames, embedded metadata, credits, caches and exported URLs. Confirm which imagery, meshes, fonts and derived assets may be distributed. Preserve required attribution, including in offline outputs. Omit restricted assets from the shared version.
