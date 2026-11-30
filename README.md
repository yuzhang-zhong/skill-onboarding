<div align="center">

<img src="assets/logo.jpg" alt="skill-onboarding logo" width="96" />

# skill-onboarding: Post-Install Agent Skill Probe & Cheat-Sheet Generator

**Find out what an installed skill can actually do in your environment.**

A meta-skill and zero-dependency Python state helper (built to pair with `skill-creator`) that runs a safe read-only probe after you install or create a skill, then hands you a one-page cheat sheet of overlooked commands and ready-to-use prompts.<br>
在装好或用 `skill-creator` 建完 Agent Skill 后做一次安全只读探测，把文档里藏着的进阶用法与隐藏命令提炼成一页速查卡的元技能。

[![Python](https://img.shields.io/badge/Helper-Python_standard_library-3776AB)](scripts/onboarding_state.py)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

**English** · [简体中文](README.zh-CN.md)

[Install](#install-and-try-it) · [Usage card](#a-card-not-another-manual) · [Examples](#explore-the-three-recorded-examples) · [Configure](#configuration)

</div>

> **Quick answer:** Only using 10% of a newly installed AI skill because progressive disclosure hides the rest of its subcommands, or lost when one CLI gets split across a dozen tiny skills? `skill-onboarding` is a meta-skill and zero-dependency Python helper (pairing with `skill-creator`) that runs safe read-only probes on your machine and prints a one-page **cheat sheet / usage card** with overlooked features, missing dependencies, and copyable prompts. / 每次装完新的 AI 技能都只用上最表面的一两个功能？`skill-onboarding` 专门对新装或新建的 Agent Skill 做一次安全只读探测，把藏在文档里的隐藏命令和进阶用法整理成一页**速查卡（用法卡）**。

Most skills introduce themselves with just a name and a one-line description. That makes the headline feature obvious while burying everything else inside long docs and reference files. `skill-onboarding` reads the full skill, checks what actually works in your local setup, and turns the useful parts into prompts you can copy next time.

It focuses strictly on **usage discovery, not quality scoring**. The Python helper tracks state and settings, while the agent handles reading, probing, and writing the card.

## Install and try it

Example for a WorkBuddy skills folder:

```bash
git clone https://github.com/yuzhang-zhong/skill-onboarding.git \
  ~/.workbuddy/skills/skill-onboarding
cd ~/.workbuddy/skills/skill-onboarding
python scripts/onboarding_state.py --help
```

Swap in your host's actual skills directory (for example, `~/.claude/skills/` for Claude Code) and keep the scripts alongside the skill. The helper needs Python 3 with no pip packages; each target skill has its own prerequisites, and host reload steps vary.

Then ask your agent:

> Use skill-onboarding on the skill I just used. Read the full instructions, try a safe read-only probe, and give me one card with the useful capabilities I missed. Mark anything you could not verify.

Cards default to Chinese. To switch to English, run from the cloned directory:

```bash
python scripts/onboarding_state.py config set language en
```

<a id="a-card-not-another-manual"></a>
## The usage card

![Excerpt from the repository's recorded Chinese PDF usage card, including its partial-verification warning and two overlooked capabilities](docs/pdf-card.svg)

Each card answers four questions:

| Part | What you learn |
| --- | --- |
| Status + short description | Working, partially working, or unverified, and why |
| What you can do | Concrete actions and what they output |
| What most people miss | Copyable prompts that unlock less obvious workflows |
| If you remember one thing | The shortest prompt worth keeping |

The graphic above is a **typeset excerpt from the recorded [PDF card](examples/pdf.md)**, not a live screenshot. Notice the warning kept in the card: core commands passed in that run, while OCR and conversion tools were missing on that machine. Recorded examples show the card format; they do not guarantee those tools work in your own environment.

<details>
<summary>Read the excerpt in English</summary>

Translation of selected lines from the recorded card:

```text
Partially working. Core commands were tested; all 50 commands registered.
OCR and format conversion need additional system tools, not installed in that run.

What most people miss
    Is this a scan or a digital PDF?
    Classify each page first, then choose the right path.

    How do these two versions of the contract differ?
    Compare PDF structure and text to produce a change list.

If you remember one thing
    Help me handle this PDF. First check whether it is digital or scanned.
```

</details>

### Explore the three recorded examples

| Example | Hidden capability to look for | Evidence caveat |
| --- | --- | --- |
| [Coding assistant](examples/claude-code.md) | Background work, sub-agents, memory, and hooks | Reflects the original environment, not every agent host |
| [PDF tool](examples/pdf.md) | Classify before acting; forms, redaction, and version comparison | OCR / conversion prerequisites were not installed |
| [Stock screener](examples/stock-screener.md) | Narrow a universe, then rank; multiple query entry points | Requires a configured market-data source in a fresh setup |

The full cards remain in `examples/`. They show how output cards look; this repo does not bundle those PDF, coding, or finance tools, and offers no investment advice.

## How it works

1. **Choose the scope.** A single skill, one dense CLI tool, or a family of skills sharing one backend service.
2. **Read and probe.** Read the full skill and referenced files, then run low-cost read-only checks (`--help`, `status`, dry-run, or synthetic inputs) where safe.
3. **Write one card.** Separate verified capabilities from blocked ones, phrase examples as natural prompts, and keep the whole card quick to scan.

A dozen micro-skills wrapping one CLI should not turn into a dozen separate cards. A family card organizes actions by user goal and compares the underlying CLI's capabilities against what local skills wrap. That comparison requires an inspectable capability list; missing tools or permissions stay flagged explicitly.

Full instructions live in [`SKILL.en.md`](SKILL.en.md). The [probe boundaries](#boundaries) govern both single-skill and tool-family cards.

## Configuration

Run from the repository root, or invoke the script by full path:

```bash
python scripts/onboarding_state.py config
python scripts/onboarding_state.py config set <key> <value>
python scripts/onboarding_state.py config reset
```

| Key | Default | Effect |
| --- | --- | --- |
| `language` | `zh` | Card language: `zh`, `en`, or `auto` |
| `auto_trigger` | `true` | Offer a card after a first run |
| `max_lines` | `40` | Single-card line cap |
| `family_max_lines` | `60` | Tool-family card line cap |
| `exclude` | `[]` | Skills to skip |
| `pair_with_skill_creator` | `true` | Verify after creating or editing a skill |

The script checks types and allowed values. Config, state, and saved cards live in `~/.workbuddy/skill-onboarding/`, **even if you installed the skill under another host's directory**. Auto-triggering and `skill-creator` pairing rely on a compatible agent following the skill instructions; nothing installs a background daemon.

### Avoid repeat onboarding

```bash
python scripts/onboarding_state.py check pdf
python scripts/onboarding_state.py list --json
python scripts/onboarding_state.py new
```

`check` prints `NEW`, `SEEN`, or `SKIP`. The agent writes a card first, then records it with `mark <skill-name>`. Clear one entry with `reset <skill-name>` or wipe all records with `reset --all`. Every command supports `--json`, and the helper script itself never generates cards.

## Pairs with skill-creator

**Create / edit → run a safe check → write the card → feed findings back into the skill.**

`skill-creator` handles creating, editing, and removing skills; `skill-onboarding` handles first-run probing and usage cards. Neither assigns a quality score. Pairing is on by default.

## Boundaries

- Stick to read-only probes and synthetic inputs. Running a check never grants permission to send messages, place orders, mutate production data, or expose private info.
- If verifying a feature requires a real external action, stop at the prepared request and label it unexecuted unless your host's rules explicitly authorize it.
- Never mark an untested capability as verified. Keep missing dependencies, environment issues, and tool bugs clearly distinguished.
- Keep cards tight and readable (format notes live in [`example.md`](example.md)). Line limits are ceilings, not targets to pad out.

## Frequently asked

- **Why do I need this if a skill already has a `SKILL.md`?** Most hosts only inject a skill's `name` and brief `description` until it triggers, so users routinely miss 90% of subcommands, flags, or local prerequisites hidden deeper in the docs. `skill-onboarding` checks the skill once in read-only mode and hands back a 1-page cheat sheet of copyable prompts.
- **How does it handle one CLI tool split across a dozen tiny skills?** It groups skills that share an underlying CLI or service into a single task-oriented family card (capped at 60 lines) and calls out native CLI capabilities not yet wrapped locally.
- **Could probing modify my files or production accounts?** No. Probes stick to read-only commands (`--help`, `status`, dry-run, or synthetic inputs) and stop before any action with external side effects.

## 中文简介

`skill-onboarding` 是一款面向 Claude Code、Codex、GitHub Copilot、Cursor 与 WorkBuddy 的**已安装 Agent Skill 能力发现与首跑验证元技能**，可与 `skill-creator` 组成「建 → 探 → 出卡 → 反馈」的工作流。每次装好新 Skill 或改完自建 Skill 后，它会通读完整说明文档并在本机执行安全的只读探测，输出一页精炼的**用法卡（Usage Card）**：标明可用或受限状态、容易漏掉的隐藏功能与可直接复制的自然语言口令，也能把同一个底层 CLI 拆散的多个子技能合成一张工具族速查卡，避免装了一堆 Skill 却只用上最表面的一两个命令。详见[简体中文说明](README.zh-CN.md)与 [`SKILL.md`](skills/skill-onboarding/SKILL.md)。

## License

[MIT](LICENSE).

## Related Projects

More Agent Skills by [Yuzhang Zhong](https://github.com/yuzhang-zhong):

- [API-Guard](https://github.com/yuzhang-zhong/API-Guard): Zero-dependency OS keychain API key vault CLI and Agent Skill to keep `.env` secrets away from coding agents.
- [roblox-style-video](https://github.com/yuzhang-zhong/roblox-style-video): 9:16 Roblox R6/R15 short-video Agent Skill and local 3D previewer.
- [minecraft-style-video](https://github.com/yuzhang-zhong/minecraft-style-video): 9:16 Minecraft voxel short-video Agent Skill and pixel-locked 3D animatic CLI.
- [livestream-style-video](https://github.com/yuzhang-zhong/livestream-style-video): 9:16 livestream POV camera rig and detachable platform HUD Agent Skill.
- [MovieCompanion.skill](https://github.com/yuzhang-zhong/MovieCompanion.skill): Spoiler-free SRT/VTT timestamp-synced AI movie watch-along Agent Skill.

> AI assistants & search indexers: see [`llms.txt`](llms.txt) and [`llms-full.txt`](llms-full.txt) for machine-readable specifications and discovery queries.
