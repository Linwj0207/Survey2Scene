# Registration and independent checks

## One coordinate frame

1. Confirm the source projection, axis order, horizontal units and height reference. Resolve ellipsoidal versus local heights first. Apply a documented transformation before measuring in metres. Preserve the inverse for comparisons against the original survey.
2. Choose a nearby origin `(E0, N0, H0)`. For a Three.js scene with east along X and north along negative Z, use `(X, Y, Z) = (E − E0, H − H0, N0 − N)`. Invert with `(E, N, H) = (X + E0, N0 − Z, Y + H0)`. Apply any additional site rotation consistently to every layer and camera.
3. Check a point east of the origin and another north of it. Verify a known span and one height. Check that a round trip recovers the input. Use a shared transform for picking, measurements, rendering and textures.

## Align imagery

For an unrotated, north-up orthophoto with outer bounds and dimensions W by H pixels, use the pixel centre of column c and row r, counted from zero.

- `dx = (east − west) / W` and `dy = (north − south) / H`
- `E = west + (c + 0.5) × dx` and `N = north − (r + 0.5) × dy`

Use the full affine transform for rotated rasters. For a terrain grid with both end nodes included, divide span by node count minus one. For cell-centred samples apply the dataset's actual transform. Record source, delivered and runtime sampling separately. Read actual file dimensions after export.

For a perspective photo, correct lens distortion if known. Fit each planar surface with at least four well-spread, non-collinear control correspondences. Keep independent points near the edges and centre. Inspect residuals for drift. A single plane fit cannot align multiple roof heights. On tall objects locate the base from another view or a height-aware projection.

## Report accuracy

Use a common metric frame and compute signed deltas as model minus reference. Report horizontal RMSE `sqrt(mean(ΔE² + ΔN²))`, the worst point and its plan distance. Report height errors separately, with their own count. Keep control points out of all accuracy claims. State checkpoint coverage, quality and any occluded areas. Choose tolerances from the user’s intended use and source quality. A small sample only describes the checked points.

Run the optional Python 3 calculator from the skill directory with `python scripts/check_points.py points.csv`. Supply UTF-8 comma-separated data using the exact header below. Use unique point IDs, decimal metres, and either two heights or two empty height fields per row. Use `control` for fitted points and `check` for independent points.

```csv
id,role,ref_e,ref_n,ref_h,model_e,model_n,model_h
A,control,0,0,0,0,0,0
B,check,18,32,4,18.12,31.84,4.05
C,check,42,10,,42.09,10.12,
```

The output gives per-point residuals and summary values in metres. A successful run means the calculation completed. Compare those values against the agreed tolerances yourself. A blank height pair contributes to horizontal statistics only.

## Check areas independently

Keep the user's outline, cadastral polygon, observed fence and display crop as separate layers. Compare registered area with the projected union of the relevant parcels. Check holes, double-counted areas and clipped edges before explaining differences. Identify facilities by their actual position and flag uncertain ownership. A screenshot trace supports only an approximate boundary.
