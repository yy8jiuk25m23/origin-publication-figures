# Agent compatibility and installation

## Portable core

The canonical skill is the bundle containing `SKILL.md`, `references/`,
`scripts/`, and `assets/`. Its YAML frontmatter uses only `name` and
`description`, so agents that support the common `SKILL.md` convention can read
the same instructions. Product-specific metadata must remain optional.

The skill is instruction plus verified examples. It does not bundle Origin,
does not install Origin, and does not bypass the agent's file, network, process,
or GUI permissions.

## Codex

Install the complete bundle at one of the Codex skill roots, normally:

```text
~/.codex/skills/origin-publication-figures/SKILL.md
```

Some Codex environments also discover `~/.agents/skills/`. The optional
`agents/openai.yaml` provides Codex UI metadata but does not change the portable
workflow.

Invoke explicitly when needed:

```text
Use $origin-publication-figures to inspect this dataset, confirm the scientific
encoding, render the final figure natively in Origin, save OPJU/PDF/PNG, and run
final-size pairwise visual QA.
```

## Trae-CN

Current Trae-CN skill installers commonly use:

```text
~/.trae-cn/skills/origin-publication-figures/SKILL.md
```

Project-local Trae skills use:

```text
<project>/.trae/skills/origin-publication-figures/SKILL.md
```

Copy the entire bundle, not only `SKILL.md`, because the router links to
references, assets, and scripts. Restart or refresh Trae-CN if its skill index
does not update. Invoke in natural language:

```text
使用 origin-publication-figures skill，把这份数据在 Origin 中原生绘制，
保留可编辑 OPJU，并按最终论文尺寸检查字号、线宽、图例、坐标轴和配色。
```

If a Trae-CN build does not discover skills automatically, add a short project
rule under `.trae/rules/` that tells the agent to read this bundle's `SKILL.md`
for Origin plotting tasks. Keep the full workflow in the skill; duplicating it
inside a rule risks truncation and version drift.

## Generic agents

For an agent with no skill registry, attach or load `SKILL.md` and allow relative
reads under the same bundle. The agent must have:

- read access to the bundle and source data;
- write access to an explicit output directory;
- permission to run local Python and Origin in the interactive Windows session;
- a way to visually inspect exported PNG/PDF files.

If the agent cannot launch Windows GUI automation, it may still inspect data and
prepare a render plan, but it must not claim that the Origin-native delivery was
completed.

## Installation helper

On Windows PowerShell, the included script can install a validated copy:

```powershell
.\scripts\install_skill.ps1 -Target Codex
.\scripts\install_skill.ps1 -Target TraeCN
.\scripts\install_skill.ps1 -Target All
```

Global installation writes outside the project and therefore requires the
user's permission in sandboxed agents.

