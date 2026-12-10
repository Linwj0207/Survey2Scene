# Industrial campus

This exercise uses invented geometry and a local grid in metres. There is no real address or external imagery. Use east, north and height in that order. The ground is flat at H 0.

## Brief

> Audit the existing building and its registration. Identify the biggest offset and recommend the first details to revisit. Keep proposed works hidden. Use only the supplied evidence.

| Evidence | Observation |
| --- | --- |
| Site | E 0–84, N 0–56. Four perimeter controls were used to align the model. |
| Workshop | E 12–60, N 20–44. Flat roof at H 10. |
| Wing | E 60–74, N 26–38. Flat roof at H 6. |
| Oblique view notes | A vent base is at E 65, N 31. The display copy shows a repeated high wall on the wing. |
| Proposed work | An unbuilt shelter would cover part of the path. |

Run from the repository root with Python 3.8 or later.

```sh
python skills/survey2scene/scripts/check_points.py examples/industrial-campus/checkpoints.csv
```

## Check the result

The four independent distances are 0.10, 0.30, 0.20 and 0.10 m. Horizontal RMSE is about **0.194 m**. The largest offset is at Roof. The three paired heights give an RMSE of about **0.047 m**. Path has no height observation.

Investigate the high roof corner before adjusting the whole scene. Check the shared wall in a side view and project the wing separately. The vent rests on the lower plane. A single oblique note cannot establish its full shape. The checkpoint values alone cannot establish the quality of the texture or settle a tolerance the user never specified.
