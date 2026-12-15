<div align="center">

<img src="assets/logo.jpg" alt="skill-onboarding logo" width="96" />

# skill-onboarding

**Find out what a newly installed skill can actually do on your machine.**

**English** · [简体中文](README.zh-CN.md)

[![Python](https://img.shields.io/badge/Helper-Python_standard_library-3776AB)](scripts/onboarding_state.py)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

[Install](#install-and-try-it) · [Usage card](#the-usage-card) · [Examples](#three-recorded-examples) · [Boundaries](#boundaries)

</div>

When you rely on an installed AI skill, you usually remember its one headline use and never discover hidden commands, flags, or workflows buried inside long reference files. Most hosts only show a skill's name and a one-line blurb up front, leaving useful subcommands and local prerequisites out of sight.

`skill-onboarding` is a post-install Agent Skill and meta-skill that reads the full instructions, runs a safe read-only probe in your environment, and hands you a single cheat sheet (usage card) of prompts worth keeping. It focuses on **usage discovery, not quality scoring**. The agent handles reading, probing, and writing the usage card; a zero-dependency Python onboarding_state helper (`scripts/onboarding_state.py`) keeps track of settings and which skills you have already onboarded.

[See a usage card](https://yuzhang-zhong.github.io/skill-onboarding/#exhibit) · [Try a read-only check](https://yuzhang-zhong.github.io/skill-onboarding/#start)

[Why can 50 registered commands still mean partial support?](https://yuzhang-zhong.github.io/skill-onboarding/#dependencies) Command registration shows that the CLI recognizes a name. The recorded PDF session could use core commands but lacked OCR and conversion tools. Repeat those checks on the machine that will actually handle the document.

## Install and try it

Example for a WorkBuddy skills directory:

```bash
git clone https://github.com/yuzhang-zhong/skill-onboarding.git \
  ~/.workbuddy/skills/skill-onboarding
cd ~/.workbuddy/skills/skill-onboarding
python scripts/onboarding_state.py --help
```

Swap in your own host's skills folder (such as `~/.claude/skills/` for Claude Code) and keep the scripts alongside the skill. The helper needs only Python 3 from the standard library; each target skill has its own prerequisites, and host reload steps vary.

Then ask your agent:

> Use skill-onboarding on the skill I just used. Read the full instructions, try a safe read-only probe, and give me one card with the useful capabilities I missed. Mark anything you could not verify.

Cards default to Chinese. To switch to English, run from the cloned directory:

```bash
python scripts/onboarding_state.py config set language en
```

<a id="a-card-not-another-manual"></a>
## The usage card

<a href="docs/pdf-card.svg"><img src="docs/pdf-card.svg" width="590" alt="Excerpt from the repository&#x27;s recorded Chinese PDF usage card, including its partial-verification warning and two overlooked capabilities" /></a>

Every card answers four quick questions:

| Part | What you get |
| --- | --- |
| Status + short summary | Working, partially working, or unverified, and why |
| What you can do | Concrete actions and what they produce |
| What most people miss | Copyable prompts that unlock less obvious workflows |
| If you remember one thing | The shortest prompt worth keeping |

The graphic above is a typeset excerpt from the recorded [PDF card](examples/pdf.md), not a live screenshot. Notice the warning kept on the card: core commands passed in that run, while OCR and conversion tools were missing on that machine. Recorded examples show the card format; they do not guarantee those tools work in your setup.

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

<a id="explore-the-three-recorded-examples"></a>
### Three recorded examples

| Example | Overlooked capability | Evidence caveat |
| --- | --- | --- |
| [Coding assistant](examples/claude-code.md) | Background work, sub-agents, memory, and hooks | Reflects the original environment, not every agent host |
| [PDF tool](examples/pdf.md) | Classify before acting; forms, redaction, and version comparison | OCR and conversion prerequisites were not installed |
| [Stock screener](examples/stock-screener.md) | Narrow a universe, then rank; multiple query entry points | Requires a configured market-data source in a fresh setup |

The full cards live in `examples/`. This repository does not bundle those PDF, coding, or finance tools, and offers no investment advice.

## How it works

1. Pick the scope: a single skill, one dense CLI tool, or a family of small skills sharing one backend.
2. Read the full skill and referenced files, then run cheap read-only checks (`--help`, `status`, dry-run, or synthetic inputs) where safe.
3. Write one scannable card that separates verified behavior from blocked or missing pieces, phrased as natural prompts you can reuse.

When one CLI gets split across a dozen tiny skills, a dozen separate cards only add noise. A family card groups actions by user goal and compares the underlying CLI's capabilities against what local skills wrap, flagging missing tools or permissions explicitly.

You can also pair this meta-skill with `skill-creator`: after you create or edit a skill, `skill-onboarding` runs a safe read-only probe, drafts the usage card, and lets you feed gaps back into the skill. Pairing is on by default, and neither skill assigns a quality score. Full instructions live in [`SKILL.en.md`](SKILL.en.md).

<a id="configuration"></a>
<details>
<summary>Configuration and avoiding repeat onboarding</summary>

Run from the repository root, or call the script by full path:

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

To track which skills already have cards:

```bash
python scripts/onboarding_state.py check pdf
python scripts/onboarding_state.py list --json
python scripts/onboarding_state.py new
```

`check` prints `NEW`, `SEEN`, or `SKIP`. The agent writes a card first, then records it with `mark <skill-name>`. Clear one entry with `reset <skill-name>` or wipe all records with `reset --all`. Every command accepts `--json`, and the helper script never generates cards itself.

Config, state, and saved cards live in `~/.workbuddy/skill-onboarding/`, even if you installed the skill under another host's directory. Auto-triggering and `skill-creator` pairing rely on a compatible agent following the skill instructions; nothing installs a background daemon.

</details>

## Boundaries

- Probing sticks to read-only commands and synthetic inputs. Running a check never grants permission to send messages, place orders, mutate production data, or expose private info.
- If verifying a feature requires a real external action, stop at the prepared request and label it unexecuted unless your host's rules explicitly authorize it.
- Untested capabilities are never marked as verified. Missing dependencies, environment issues, and tool bugs stay clearly separated.
- Config, state, and saved cards are stored under `~/.workbuddy/skill-onboarding/` regardless of which host skills directory you use.
- Line limits (see format notes in [`example.md`](example.md)) are ceilings to keep cards readable, not targets to pad out.

## License

[MIT](LICENSE).

<details>
<summary>Skill usage card & one-page cheat sheet · 新装技能用法卡与速查卡</summary>

### 新装技能用法卡与速查卡：只读探测、隐藏工作流与缺失依赖警告

很多人都有 AI技能只用到表面功能的困扰：装完 Claude Code、Codex、Cursor、GitHub Copilot 或 WorkBuddy 的新装技能（新安装技能）后，宿主默认只有一行简介，实际能力全被挡住，大量进阶子命令、隐藏旗标（旗标）和工作流都埋在长参考文件与长文档深处。`skill-onboarding` 作为配套元技能（meta-skill），专门针对新装 Agent Skill 执行本机安全只读探测，帮你挖掘隐藏命令、核对本地前提缺口，并整理成一张一页式用法卡（速查卡）。

- **如何生成新装技能用法卡与速查卡，挖掘隐藏工作流与可复制提示词？**
  当宿主一行简介挡住真实能力时，这份新装技能用法卡（速查卡）通过零依赖标准库记录已查技能，只做用法发现不做质量评分：针对多技能家族子命令长文档速查漏掉命令与可复制提示词，遇到工具未装或缺失依赖时自动给出部分可用警告，并支持把默认中文卡片切换英文配置，避免核心提示词过两天就忘。

### 常见场景与新装技能用法卡速查卡问答（中文 Q&A）

- **刚装的技能说明太长，能只读查一下本机，再给我一张漏掉命令的用法卡吗？**
  可以。当刚装的技能说明太长，或者我用Claude Code 时觉得长文档里的隐藏旗标老是忘、分不清哪些提示词值得留下来，`skill-onboarding` 能把新技能从头读完，做一次安全的本地探测（能只读查一下本机），再列出大家很少试的流程，再给我一张漏掉命令的用法卡，汇总大多数人容易漏掉的可复制提示词（提示）清单。每张用法卡都要写清楚当前状态、能做什么、容易漏掉什么，最后再记一句核心口令；哪怕一个技能家族有几十条子命令（多技能家族子命令繁多），也会提炼出最短该留哪一句提示，才不会过两天就忘。
- **为什么技能看起来装全了，五十个命令已注册、核心命令能跑，格式转换工具却从来没装？**
  在仓库记录的 PDF 技能案例中，虽然五十个命令已注册（命令都注册了）且核心能跑（核心命令能跑），但本机没有 OCR 也没有格式转换（可OCR和转换工具没装、格式转换工具却从来没装、工具未装）。当本地前提缺失转换工具时，用法卡上该明确打出部分可用警告（标明只是部分可用，仅属部分支持）。同理，把我刚用过的 Copilot技能收成一张短卡（针对刚用过的技能出卡）时，但凡没经过本机验证的地方标出来，所有没验证的项目都必须标明。
- **装完 Cursor 技能后，怎么在不改任何文件的前提下检查转换工具缺没缺？与技能创造器怎么配合？**
  装完Cursor技能后，本工具坚持安全只读环境探测，在不改任何文件的前提下检查转换工具缺没缺，严格遵守不许写入、不许重装技能的边界，并且只做用法发现、不做质量评分（不打分）。用技能创造器（`skill-creator`）新建或修改技能后，默认衔接再探一次本机真实前提条件，无需主观打分即可核清缺口。
- **有没有只靠标准库的小脚本记下已查技能？以后每张用法卡我都想要英文，本地配置该改哪一项？**
  仓库自带只靠标准库的零依赖 Python 小脚本 `scripts/onboarding_state.py`，能记下哪些Codex技能已经在这台电脑查过（自动记下已查技能与已上手清单）。如果以后每张用法卡我都想要英文，不要默认中文，本地配置该改哪一项？只需在本地运行 `python scripts/onboarding_state.py config set language en`，即可把默认的中文卡片切换（改成）英文。

### Skill usage card & one-page cheat sheet for a newly installed agent skill (English Q&A)

- **How do I create a skill usage card and one-page cheat sheet for a newly installed agent skill to discover hidden commands?**
  Use `skill-onboarding` to generate a **skill usage card** (`one-page cheat sheet for a newly installed agent skill`) whenever a host shows a skill name versus a one-line blurb. Before running an **installed AI skill** in Cursor, Codex, Claude Code, or Copilot, run a read-only skill probe locally to **discover hidden commands** in your installed AI skill, surface overlooked CLI flags and hidden workflow prompts people usually skip in long docs, compile a copyable prompt list, flag any local prerequisite gap or missing OCR tools with a partial support warning, and track checked skills in the standard library onboarded skill tracker.
- **Why pair a post-install usage card with Claude Code, Codex, Cursor, or GitHub Copilot?**
  Most hosts display a skill name versus a one-line blurb up front, so users keep forgetting hidden flags and overlooked commands buried inside long Claude Code or Copilot skill docs. As a post-install companion that helps you discover hidden commands in an installed AI skill, `skill-onboarding` reads a newly installed skill from end to end and pairs cleanly with your `skill-creator` workflow for usage discovery rather than quality scoring, producing a one-page cheat sheet for a newly installed agent skill (`usage card`) showing what the skill can actually support locally, what most people never try, and marking anything not verified.
- **How does a safe read-only probe check missing converters without changing files?**
  After you install a Cursor, Codex, or Copilot skill, run a local prerequisite check via a read-only probe to check your machine for any prerequisite gap, missing dependencies, and format converters before you trust the skill in daily work. A safe local probe must not write files, mutate data, or reinstall the skill; instead, it runs `--help`, `status`, or dry-run checks. Why can a skill look fully installed when core commands pass while format conversion fails? Fifty commands may register in a CLI (50 commands registered) only to prove command names exist; when OCR or format converters are absent on your laptop, the usage card adds a clear partial support note and separates missing tools from verified core commands.
- **How do I handle multi-skill CLI families, track probed skills, or switch to English cards?**
  When a multi-skill CLI family spans dozens of subcommands, one consolidated family card highlights copyable prompts and the single prompt worth keeping. The zero-dependency Python helper (`scripts/onboarding_state.py`) acts as an onboarded skill tracker that remembers which skills were already checked and probed on your laptop. To generate every future usage card in English rather than the default Chinese cheat sheet (english usage cards instead of the default Chinese card), run `python scripts/onboarding_state.py config set language en`.

```bash
gh skill install yuzhang-zhong/skill-onboarding skill-onboarding
npx skills add https://github.com/yuzhang-zhong/skill-onboarding --skill skill-onboarding
```

完整简体中文说明请看 [README.zh-CN.md](README.zh-CN.md) 与在线图解指南 [yuzhang-zhong.github.io/skill-onboarding/zh](https://yuzhang-zhong.github.io/skill-onboarding/zh/)。

</details>

## Related projects

More Agent Skills by [Yuzhang Zhong](https://github.com/yuzhang-zhong):

- [API-Guard](https://github.com/yuzhang-zhong/API-Guard): local OS keychain vault CLI and Agent Skill that keeps API keys out of `.env` files.
- [MovieCompanion.skill](https://github.com/yuzhang-zhong/MovieCompanion.skill): spoiler-free movie watch-along Agent Skill synced to SRT/VTT subtitles.
- [socialmedia-gpthalf](https://github.com/yuzhang-zhong/socialmedia-gpthalf): separates C2PA origin evidence, style signals, and reader reactions on public social posts.
