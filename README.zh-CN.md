# ![Survey2Scene · 实景复刻](brand/cover.png)

[English](README.md) · [试跑示例](examples/industrial-campus/README.md) · [项目图标](skills/survey2scene/assets/survey2scene.png) · [MIT 许可](LICENSE)

**实景复刻｜用真实场地资料搭建和核对交互式三维场景。**

把测量表、航拍照片、地籍图或已有模型交给编程助手。Survey2Scene 帮它整理证据、配准影像、复刻现状，再用固定机位找出偏差和需要现场补测的位置。只想审查模型时，也可以要求它保留项目原样。

这个 Skill 提供操作流程和两个本地检查脚本。读取地理数据、编写场景代码和运行网页需要编程助手具备相应工具。

## 用示例试跑

在仓库根目录运行以下命令。检查点计算器只依赖 Python 3.8 或更高版本的标准库。

```sh
python skills/survey2scene/scripts/check_points.py examples/industrial-campus/checkpoints.csv
```

示例有 4 个独立检查点，平面均方根误差约 **0.194 米**，最大偏差出现在 **Roof，达到 0.300 米**。如果约定每个点最多偏差 0.25 米，只看整体误差就会漏掉这处问题。计算时排除了参与配准的 4 个控制点，高程缺测的点只参与平面统计。

| 虚构场地 | 可以练习的任务 |
| --- | --- |
| [工业园区](examples/industrial-campus/README.md) | 找出误差最大的屋角，判断通风设备属于哪层屋面。 |
| [高速服务区](examples/highway-service-area/README.md) | 沿车道核对行驶方向，判断测算桥下净空还缺哪些资料。 |
| [住宅街区](examples/residential-district/README.md) | 先画二维核对图，区分绿篱和地籍边界，保留共用步道。 |

三个案例都使用虚构的局部米制坐标，可以离线阅读。示例提供任务、观测记录和核对结果，不含真实场地影像或成品三维模型。

## 在项目里使用

复制完整的 [survey2scene 目录](skills/survey2scene/)，保留所有子目录。按使用的客户端选择目标位置，打开项目后在技能列表中确认已识别 Survey2Scene。

| 客户端 | 复制后主文件应在 | 调用方式 |
| --- | --- | --- |
| [Codex CLI](https://developers.openai.com/codex/skills/) | `.agents/skills/survey2scene/SKILL.md` | `$survey2scene` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/survey2scene/SKILL.md` | `/survey2scene` |

首次使用时，可以让助手阅读上面任一示例。实际项目中，说明要还原的时点、范围和需要保持不变的内容。

> 用 Survey2Scene 对照航拍原图和测量表检查现有厂房。先给我一张朝北的二维叠图，列出独立检查点的最大偏差和需要补测的屋面高度。等我确认后再改模型。

> 在现有 Three.js 项目里复刻街区现状，拟建扩建部分单独成层。保存总览、入口和屋顶三个机位，说明哪些检查已在目标设备上做过。

## 能得到什么

- 资料记录，包括采集时间、平面与高程基准、来源署名和不确定项。
- 按任务需要复核的地形、建筑、道路与植被，现状和拟建内容可分开查看。
- 可重复使用的机位和偏差清单。需要网页交付时，核对真实入口、导出尺寸和目标设备的离线表现。

[资料选择指引](skills/survey2scene/references/sources.md)包含德国测绘目录的常用检索词，也说明了如何使用其他地区的 CAD、点云和无人机资料。实际项目请使用获准使用的资料，凭据和原始文件留在私有项目中。

## 可选的局部修图检查

编辑前划定选区。使用尺寸相同的单帧无损图像，遮罩中纯白允许修改，纯黑表示保护。遮罩须同时含有黑白两色，不能含灰色过渡。

```sh
python -m pip install Pillow
python skills/survey2scene/scripts/check_edit_mask.py original.png edited.png mask.png
```

退出码 0 表示区内有变化且区外像素完全一致。1 表示改动越界或选区内没有变化。2 表示输入无效。选区内的几何和数量仍需对照原图检查，详见[交付检查](skills/survey2scene/references/delivery.md)。

## 参与维护

请使用虚构示例。安装 Pillow 后运行 `python -m unittest discover -s tests -v` 做完整测试。暂存文件后运行 `python tools/check_release.py` 检查 Git 暂存区。可用 `--deny-file` 指定以 UTF-8 保存、每行一个词的私有排除词表。把词表放在仓库外。分享前另行检查提交历史、提交身份和资料署名。

发布检查只放行已审核的图标和封面。替换图片前，请先检查画面和内嵌元数据，再更新[发布检查脚本](tools/check_release.py)中对应的 SHA-256 校验值。

仓库中的文件采用 [MIT 许可](LICENSE)。另行添加的地图、照片、字体和模型需要单独核对使用与署名条件。
