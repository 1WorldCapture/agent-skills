# Agent Skills

Project-local Agent Skills installable from GitHub with the open `npx skills` CLI.

This repository never distributes HeroUI Pro source code, credentials, or licensed artifacts. Users must provide their own HeroUI access credentials when a skill requires them.

## Skills catalog

| Skill | Purpose |
| --- | --- |
| `agent-workspace-bootstrap` | 跨 Harness 的 Agent 工作区脚手架：默认以当前工作目录为 Agent Home，先运行交互式 Bootstrap Wizard 收集必填身份信息，再生成 `AGENTS.md`、`.agents/skills` 技能根、身份与行为文件、可审计记忆、routines、日志与 artifacts；支持通过 `--harness cursor` / `--harness zcode` 按需生成平台适配层，只补缺失文件，可幂等重跑并校验。另含可选的 `board-init` 模式，直接使用 Vercel Board 原生权限。 |
| `agents-md` | 按原则与松散骨架创建或维护项目根目录的英文 `AGENTS.md`（含一周新鲜度与 handcraft 只读保留）。 |
| `freetalk` | 通过简短自然的自由对话梳理模糊想法，并把关键观点持续沉淀到 `docs/freetalk.md`。 |
| `light-ocr-text-extraction` | 使用 light-ocr 离线提取图片文字、置信度与坐标，并自动解码 TIFF 等格式。 |
| `live-artifact` | 在对话中引用和编辑 LiveArtifact 的文档、画板与设计稿。 |
| `live-canvas` | 在对话侧栏打开 LiveCanvas 远程画板，分步绘制并处理账号连接。 |
| `mission-crew` | Captain → PM 任务编排：对齐目标、写临时 OpenSpec BRIEF、在 worktree 中只拉起 PM，并由 PM 产出 proposal。 |
| `pi-sdk` | 在 Pi Coding Agent SDK（`@earendil-works/pi-coding-agent`）上构建自定义 Agent 的参考：从跑通第一个会话，到定制行为、工具与运行时扩展。 |
| `setup-heroui-pro` | Scaffold or upgrade HeroUI Pro Web, Native, and monorepo projects through a resumable workflow with credential preflight, stable/beta enforcement, atomic project-local Skill downloads, and redacted MCP verification. |
| `translate-offline-html-books` | 逐章翻译离线 HTML 书籍，复用原书资源，维护译本目录并检查代码、锚点和链接。 |

## Install

List available skills:

```bash
npx skills add 1WorldCapture/agent-skills --list
```

The `skills` CLI installs one copy into the cross-agent directory: `.agents/skills/<name>` for a project, `~/.agents/skills/<name>` with `--global`. Every agent that follows the `.agents` convention reads that same copy, so the commands below pass no `--agent` flags. Use `--agent <name>` only to also place agent-specific copies or symlinks under directories such as `.claude/skills/`. For `agent-workspace-bootstrap`, the Cursor and ZCode instructions below show how to install directly into `~/.cursor/skills/` or `~/.zcode/skills/` without writing into `~/.agents/skills/`.

Install `setup-heroui-pro` into the current project:

```bash
npx skills add 1WorldCapture/agent-skills \
  --skill setup-heroui-pro \
  --yes
```

Do not add `--global`: the HeroUI setup workflow is designed for project-local installation.

安装图片 OCR 技能：

```bash
npx skills add 1WorldCapture/agent-skills \
  --skill light-ocr-text-extraction \
  --yes
```

该技能也可以全局安装：

```bash
npx skills add 1WorldCapture/agent-skills \
  --skill light-ocr-text-extraction \
  --global \
  --yes
```

全局安装自由讨论与思路沉淀技能：

```bash
npx skills add 1WorldCapture/agent-skills \
  --skill freetalk \
  --global \
  --yes
```

安装 / 全局安装 `AGENTS.md` 维护技能：

```bash
npx skills add 1WorldCapture/agent-skills \
  --skill agents-md \
  --yes
```

```bash
npx skills add 1WorldCapture/agent-skills \
  --skill agents-md \
  --global \
  --yes
```

安装 Mission Crew（Captain → PM）技能：

```bash
npx skills add 1WorldCapture/agent-skills \
  --skill mission-crew \
  --yes
```

也可全局安装：

```bash
npx skills add 1WorldCapture/agent-skills \
  --skill mission-crew \
  --global \
  --yes
```

安装 Pi Coding Agent SDK 学习与集成技能：

```bash
npx skills add 1WorldCapture/agent-skills \
  --skill pi-sdk \
  --yes
```

也可全局安装：

```bash
npx skills add 1WorldCapture/agent-skills \
  --skill pi-sdk \
  --global \
  --yes
```

Pi 从 `~/.agents/skills/` 和项目下受信任的 `.agents/skills/` 发现技能，所以不需要再往 `~/.pi/agent/skills/` 或 `.pi/skills/` 额外拷贝一份，也不需要 `pi --skill <path>`。

安装跨 Harness 的 Agent 工作区脚手架（`agent-workspace-bootstrap`）：

- **Cursor（安装到自定义 `~/.cursor/skills/` 或项目 `.cursor/skills/`，不写入 `~/.agents/skills/`）**：`npx skills` CLI 将 Cursor 归类为 universal agent，即使加 `--agent cursor --copy` 仍会写入 `~/.agents/skills/`。若希望只落在 Cursor 自己的技能目录：

```bash
# 全局安装到 ~/.cursor/skills/agent-workspace-bootstrap/
rm -rf ~/.cursor/skills/agent-workspace-bootstrap && \
mkdir -p ~/.cursor/skills/agent-workspace-bootstrap && \
curl -fsSL https://github.com/1WorldCapture/agent-skills/archive/refs/heads/main.tar.gz | \
  tar -xz --strip-components=3 -C ~/.cursor/skills/agent-workspace-bootstrap \
  agent-skills-main/skills/agent-workspace-bootstrap
```

项目级安装到 `<project>/.cursor/skills/agent-workspace-bootstrap/`：

```bash
rm -rf .cursor/skills/agent-workspace-bootstrap && \
mkdir -p .cursor/skills/agent-workspace-bootstrap && \
curl -fsSL https://github.com/1WorldCapture/agent-skills/archive/refs/heads/main.tar.gz | \
  tar -xz --strip-components=3 -C .cursor/skills/agent-workspace-bootstrap \
  agent-skills-main/skills/agent-workspace-bootstrap
```

- **ZCode（安装到 `~/.zcode/skills/` 或项目 `.zcode/skills/`，不写入 `~/.agents/skills/`）**：带上 `--agent zcode --copy --yes`：

```bash
# 全局安装到 ~/.zcode/skills/agent-workspace-bootstrap/
npx skills add 1WorldCapture/agent-skills \
  --skill agent-workspace-bootstrap \
  --global \
  --agent zcode \
  --copy \
  --yes
```

```bash
# 项目级安装到 <project>/.zcode/skills/agent-workspace-bootstrap/
npx skills add 1WorldCapture/agent-skills \
  --skill agent-workspace-bootstrap \
  --agent zcode \
  --copy \
  --yes
```

- **其他通用 Agent（Codex、Antigravity 等）**：

```bash
npx skills add 1WorldCapture/agent-skills \
  --skill agent-workspace-bootstrap \
  --yes
```

Grok has no dedicated CLI target. It reads Claude Code project Skills, so install with `--agent claude-code` when a Skill must be visible to Grok specifically.

To opt out of anonymous `skills` CLI telemetry:

```bash
DISABLE_TELEMETRY=1 npx skills add 1WorldCapture/agent-skills \
  --skill setup-heroui-pro \
  --yes
```

## Use

想用 Captain → PM 方式立项（写 BRIEF、worktree 中只起 PM、产出 OpenSpec proposal）时调用：

```text
$mission-crew
```

默认以 Captain 身份与用户对齐 high-level 目标，写入 `openspec/changes/<slug>/BRIEF.md`，再运行技能内 `scripts/kickoff-pm.sh` 将 BRIEF **移动**到新 worktree 并任命 PM。v1 停在 proposal，不自动拉起 Design/Coding/Verification。

想从一个模糊念头开始自由讨论，并把逐渐清晰的关键内容沉淀到项目文档时调用：

```text
$freetalk
```

技能默认维护当前工作区的 `docs/freetalk.md`，将它整理为当前最佳理解，而不是逐字聊天记录。每轮对话只推进一个重点，并保持简短自然。

想创建或维护项目根目录的 `AGENTS.md` 时调用：

```text
$agents-md
```

技能说明为中文，写出的 `AGENTS.md` 为英文。无文件则创建；有文件则按 git（或 mtime）判断是否超过一周再更新。一周内默认跳过，除非用户明示要求更新。更新时完整保留 `## Handcraft` 人类手写章节。

想基于 Pi 做一个自己的 Agent、把 Pi Agent 嵌入应用，或扩展与调试已有的 Pi Agent 时调用：

```text
$pi-sdk
```

`SKILL.md` 自带跑通第一个 Agent 所需的全部内容：心智模型、启动路径、核心概念表与常见故障；提示词与 Skills、工具、扩展钩子、内核改动这四类深入内容按任务从 `references/` 按需读取。本地只保留一个最小可运行示例，其余示例改为指向上游仓库 [earendil-works/pi](https://github.com/earendil-works/pi) `main` 分支的链接，避免技能内的拷贝随上游更新而过时。

想为一个新项目（或已有项目）搭一套可移植的 Agent 工作区时调用：

```text
$agent-workspace-bootstrap
```

技能运行包内的 `scripts/bootstrap.py`，提供 `bootstrap`、`repair`、`validate`、`status` 四种基础模式和 `--dry-run` 预览。`bootstrap` 默认启动交互式向导，以当前工作目录为 Agent Home；只有完成必填身份信息并确认后才会写入文件。默认生成跨 Harness 的干净基线（`--harness portable`），也可按需加 `--harness cursor`（生成 `.cursor/rules/agent-workspace.mdc` 引导规则和 `.cursor/skills/`）或 `--harness zcode`（或逗号组合 `--harness cursor,zcode`）。它只创建缺失的路径，不覆盖已有的 `AGENTS.md`、身份文件、记忆与 routines；定制完成后用 `validate` 做一次只读检查。自动化调用必须显式传 `--non-interactive` 和全部必填字段。

要把项目接入 Vercel Board 时，明确要求才会运行第五种模式 `board-init`，普通的 `bootstrap` 不涉及 Board。它默认按自部署的 Board（`vb serve`）生成：`--board-url` 必填，取 `vb serve` 打印的 `BOARD_URL`；生成的命令一律是 `vb <command> --as <profile> --url <board_url>`，不涉及 Vercel 登录。它会在当前项目里安装官方的 Board Skill（`npx skills add vercel/board --skill board --yes`），并生成 `INTEGRATIONS/VERCEL_BOARD.md`（Board 地址、profile、允许的 channel、原生权限边界）和 `ROUTINES/vercel-board-triage.md`。凭证不会写进项目，也不会创建定时任务。Board 的实际权限由 Board 原生 grants 决定，不再选择 Observe、Progress、Worker 等本地策略。在对话里使用时，Agent 先问清 Board URL、profile、channel，再用 `--non-interactive` 传给脚本。用 Vercel 托管的 Board 时加 `--board-hosting vercel`。

提取 PNG、JPEG、单页 TIFF、静态 WebP、静态 GIF 或 AVIF 图片中的文字时调用：

```text
$light-ocr-text-extraction
```

技能在本机使用 PP-OCRv6 Small，生成未经人工修改的纯文本、带坐标与置信度的 JSON，以及中文质量报告。PDF 需要先逐页渲染为图片。

After installation, invoke the Skill from a supported Agent:

```text
$setup-heroui-pro
```

The Skill runs two phases:

1. Scaffold or upgrade a Web, Native, Web monorepo, or Web+Native monorepo and install HeroUI Pro through `hpsetup`.
2. Configure project-local `hpmcp`, HeroUI Agent Skills, credentials, and MCP files for the selected Agents.

For a new setup, prefer the resumable orchestrator exposed by the installed Skill:

```bash
node .agents/skills/setup-heroui-pro/scripts/setup.mjs \
  --root . \
  --topology web \
  --scaffold fast \
  --agents grok,codex,claude,cursor \
  --channel stable
```

It stops safely when either credential is empty and resumes from `.agent/setup-state.json` after credentials are set outside chat. Use `check-credentials.mjs` to see only `available`/`empty` status, never values.

The setup Skill itself remains managed by `npx skills`. Downloaded HeroUI vendor Skills and a reviewable mirror of the setup Skill live under the target project's `.agent/` directory.

## Credentials

Never pass credentials in a URL, commit, MCP file, or chat message. The generated project reads:

```dotenv
HEROUI_KEY=
HEROUI_PERSONAL_TOKEN=
```

from the process environment or the gitignored `.agent/.env.local` file. Local credential files are written with mode `0600` on POSIX systems.

## Update

Update a project installation after the source has been published to GitHub:

```bash
npx skills update setup-heroui-pro --project --yes
```

Invoke `$setup-heroui-pro` once after updating so the Skill refreshes its `.agent/skills/setup-heroui-pro` mirror without overwriting the npx-managed discovery copy.

The CLI may list but not update installations whose recorded source is a local filesystem path. Use local sources for development tests and GitHub sources for update verification.

## Remove

```bash
npx skills remove setup-heroui-pro --yes
```

Add `--agent '*'` to also clear agent-specific copies created by an earlier `--agent` install.

Removal does not automatically delete project files previously generated under `.agent/`, `.agents/`, `.codex/`, `.cursor/`, `.grok/`, or `.mcp.json`. Review those files before removing them.

## Private repository

Use an SSH URL when the repository is private:

```bash
npx skills add git@github.com:1WorldCapture/agent-skills.git --list
```

## Develop

Requirements: Node.js 18 or newer.

```bash
npm run validate
npm test
npx skills add "$PWD" --list
```

Each directory under `skills/` must be self-contained. Runtime scripts and references needed by a Skill must live inside that Skill's directory; repository-level scripts are validation tooling only.

## Release

Use repository-level semantic versions. Validate local discovery, installation, credential gating, and safe runtime verification before creating a GitHub release.
