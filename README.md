# Origin Publication Figures

跨 Agent 的 Origin/OriginPro 投稿级科研绘图技能。它以 Origin 原生可编辑
对象完成最终成图，使用 Python 进行明确的数据整理、派生列计算、自动化驱动
和视觉质检，并交付 OPJU、PDF、PNG 及按期刊要求生成的 TIFF。

## 核心能力

- Origin 原生折线、置信区间、散点拟合、柱状误差、箱线原始点、热图和分布图
- 最终物理尺寸下的字号、字重、线宽、标记、柱宽、图例和坐标轴优化
- Python 与 Origin 单图同尺寸对照，避免总览缩放掩盖视觉差异
- 数据角色确认、派生列留存、OPJU 可编辑性和多格式交付验证
- Codex、Trae-CN 及通用 `SKILL.md` Agent 兼容

## 安装

### Codex

将完整目录复制到：

```text
~/.codex/skills/origin-publication-figures/
```

### Trae-CN

将完整目录复制到：

```text
~/.trae-cn/skills/origin-publication-figures/
```

项目级 Trae 技能可放在：

```text
<project>/.trae/skills/origin-publication-figures/
```

Windows 用户也可运行：

```powershell
.\scripts\install_skill.ps1 -Target All
```

## 使用

```text
使用 $origin-publication-figures 检查这份数据，在 Origin 中原生绘制，
保存可编辑 OPJU，并按论文最终尺寸检查字号、线宽、图例、坐标轴和配色。
```

完整工作流见 [SKILL.md](SKILL.md)，六张实例见
[six-worked-examples.md](references/six-worked-examples.md)。

## 示例

![Six Origin-native scientific figures](assets/examples/origin_gallery_overview.png)

### Python 与 Origin 六图对照

![Python and Origin six-figure comparison](assets/examples/python_vs_origin_six_comparison.png)

六个可编辑 Origin 项目位于 `assets/opju/`，示例公共数据位于
`assets/data/`，复现脚本为 `scripts/origin_six_examples.py`。

## 环境

- Windows 10/11
- 本地 Origin/OriginPro
- 兼容的 Python 与 `originpro`
- 示例复现依赖 pandas、NumPy、SciPy 和 Pillow

本仓库不捆绑或安装 Origin，也不与 OriginLab Corporation 存在隶属、赞助
或背书关系。

## License

MIT License。公开示例数据的来源记录在 `assets/data/sources.json` 和
`assets/PROVENANCE.md` 中。
