# ![Survey2Scene](brand/cover.png)

[简体中文](README.zh-CN.md) · [Sample data](examples/industrial-campus/README.md) · [App icon](skills/survey2scene/assets/survey2scene.png) · [MIT](LICENSE)

**From real-world data to interactive 3D environments.**

Survey2Scene is an agent skill for reconstructing and checking existing sites. Give your coding agent a survey, an aerial photo, a map or a 3D project. It can trace the evidence, align the layers, build or review the scene and flag what still needs a field measurement.

The skill provides instructions and two local checks. Your agent supplies the tools for reading geodata, writing scene code and testing a viewer. You can start with a review and keep the model unchanged.

## Try it without site data

Run this command at the repository root with Python 3.8 or later. The checkpoint calculator uses the standard library.

```sh
python skills/survey2scene/scripts/check_points.py examples/industrial-campus/checkpoints.csv
```

The four independent checkpoints give a horizontal RMSE of **0.194 m**. The worst point is **Roof at 0.300 m**. If every point must be within 0.25 m, the roof fails even though the overall error looks small. The calculator excludes the four fitting controls and handles missing heights separately.

| Synthetic example | What to try |
| --- | --- |
| [Industrial campus](examples/industrial-campus/README.md) | Find the misplaced roof corner and check which level carries a vent. |
| [Highway service area](examples/highway-service-area/README.md) | Follow traffic through a crossing and identify the missing clearance measurement. |
| [Residential district](examples/residential-district/README.md) | Draw a 2D review plan, distinguish a hedge from a parcel edge and preserve a shared path. |

These are offline exercises with invented observations, local grids in metres and worked answers. No real imagery or finished models are included.

## Add it to a project

Copy the complete [survey2scene folder](skills/survey2scene/) to the destination for your client. Keep its subfolders together. Open the target project and check that Survey2Scene appears in the skill list.

| Client | Main file after copying | Invoke |
| --- | --- | --- |
| [Codex CLI](https://developers.openai.com/codex/skills/) | `.agents/skills/survey2scene/SKILL.md` | `$survey2scene` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/survey2scene/SKILL.md` | `/survey2scene` |

Point the agent at a sample brief, or give it a site, target date and scope.

> Use Survey2Scene to review my existing workshop against the drone photos and survey. First return a north-up plan with the survey lines superimposed on the imagery, the largest independent registration errors and a list of unverified roof heights. Wait for my review before editing the model.

> Reconstruct the existing block in the current Three.js project. Keep the proposed extension separate. Save overview, entrance and roof views. Report which checks you could run on the target device.

## What to expect

- A source log with dates, coordinate and height references, credits and uncertainty.
- Terrain, buildings, roads and vegetation checked at the requested level of detail. Proposed changes stay separate.
- Repeatable cameras and a short list of discrepancies. For viewer work, check the actual export, entry point and offline behavior on the requested device.

The [source guide](skills/survey2scene/references/sources.md) includes German catalogue terms and a workflow for local CAD, point clouds and drone imagery in other regions. Keep credentials and private evidence out of public examples.

## Optional image check

Agree on the mask before editing. Use equal-size, single-frame, lossless images. White permits changes and black protects the rest. The grayscale mask must contain both values and no intermediate gray.

```sh
python -m pip install Pillow
python skills/survey2scene/scripts/check_edit_mask.py original.png edited.png mask.png
```

Exit 0 means at least one selected pixel changed and all protected pixels matched. Exit 1 flags a protected change or an empty edit. Exit 2 reports invalid input. Review the geometry inside the selection separately. See the [delivery guide](skills/survey2scene/references/delivery.md).

## Contributing

Use synthetic examples. Run `python -m unittest discover -s tests -v` with Pillow installed for the full suite. After staging, run `python tools/check_release.py` to inspect the index. Optionally pass `--deny-file` with an external UTF-8 file containing one private term per line. Keep that file outside the repository. Review the history, author identity and asset credits separately before sharing.

The release check accepts only the reviewed icon and cover. Before replacing either image, inspect its content and embedded metadata, then update its SHA-256 digest in [the release checker](tools/check_release.py).

The [MIT license](LICENSE) covers the files in this repository. Check separate permissions and attribution for any maps, photos, fonts or models you add.
