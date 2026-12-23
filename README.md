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

<a href="examples/pdf.md"><img src="docs/usage-card.webp" width="610" alt="Usage card for a PDF skill: partly usable on this machine, OCR and conversion tools missing, prompts most people miss, and one worth keeping" /></a>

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

Or install with the GitHub CLI or the cross-agent Skills CLI:

```bash
gh skill install yuzhang-zhong/skill-onboarding skill-onboarding
npx skills add https://github.com/yuzhang-zhong/skill-onboarding --skill skill-onboarding
```

Then ask your agent:

> Use skill-onboarding on the skill I just used. Read the full instructions, try a safe read-only probe, and give me one card with the useful capabilities I missed. Mark anything you could not verify.

Cards default to Chinese. To switch to English, run from the cloned directory:

```bash
python scripts/onboarding_state.py config set language en
```

<a id="a-card-not-another-manual"></a>
## The usage card

<a href="docs/pdf-card.svg"><img src="docs/pdf-card.svg" width="590" alt="Excerpt from the repository&#x27;s recorded Chinese PDF usage card, including its partial-verification warning and two overlooked capabilities" /></a>

Every card answers five quick questions:

| Part | What you get |
| --- | --- |
| Status + short summary | Working, partially working, or unverified, and why |
| Installed from | The repository or site your installer recorded, or "source unknown" |
| What you can do | Concrete actions and what they produce |
| What most people miss | Copyable prompts that unlock less obvious workflows |
| If you remember one thing | The shortest prompt worth keeping |

The graphic above is a typeset excerpt from the recorded [PDF card](examples/pdf.md), not a live screenshot. Notice the warning kept on the card: core commands passed in that run, while OCR and conversion tools were missing on that machine. Recorded examples show the card format; they do not guarantee those tools work in your setup. They were made before cards showed the source.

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
| `language` | `zh` | Card language: `zh`, `en`, or `auto` (follows the language you write in) |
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

To see where a skill was installed from:

```bash
python scripts/onboarding_state.py source ~/.claude/skills/pdf
```

`check` prints `NEW`, `SEEN`, or `SKIP`. The agent writes a card first, then records it with `mark <skill-name>`. Clear one entry with `reset <skill-name>` or wipe all records with `reset --all`. Every command accepts `--json`, and the helper script never generates cards itself.

Config, state, and saved cards live in `~/.workbuddy/skill-onboarding/`, even if you installed the skill under another host's directory. Auto-triggering and `skill-creator` pairing rely on a compatible agent following the skill instructions; nothing installs a background daemon.

</details>

## Boundaries

- Probing sticks to read-only commands and synthetic inputs. A skill that generates files writes its test output to a temporary directory, which is deleted afterwards. Running a check never grants permission to send messages, place orders, mutate production data, or expose private info.
- If verifying a feature requires a real external action, stop at the prepared request and label it unexecuted unless your host's rules explicitly authorize it.
- Untested capabilities are never marked as verified. Missing dependencies, environment issues, and tool bugs stay clearly separated.
- Config, state, and saved cards are stored under `~/.workbuddy/skill-onboarding/` regardless of which host skills directory you use.
- Line limits (see format notes in [`example.md`](example.md)) are ceilings to keep cards readable, not targets to pad out.

## License

[MIT](LICENSE).

## FAQ

**What does skill-onboarding add beyond the skill's own docs?**
It reads the full skill and its referenced files, runs a safe read-only probe on your machine, and writes one usage card: what works, what you can do, what most people miss, and the one prompt worth keeping. It does usage discovery, not quality scoring.

**Will the probe change files or take real actions?**
It leaves your files as they were. Probing sticks to read-only commands such as `--help`, `status` and dry runs, plus synthetic inputs. For a skill that generates files, the probe writes its test output to a temporary directory and deletes it afterwards. If checking a feature needs a real external action, the card stops at the prepared request and labels it unexecuted unless your host's rules explicitly allow it.

**Why can a skill be "partially working" when all its commands are registered?**
Registration only shows that the CLI recognizes a command name. In the recorded PDF example, all 50 commands registered and core commands passed, but OCR and conversion tools were missing on that machine, so the card says so and keeps missing tools apart from verified behavior.

**How do I get cards in English?**
Cards default to Chinese. To always get English, run `python scripts/onboarding_state.py config set language en` from the skill folder. Setting `language` to `auto` instead follows the language you write in, so cards come out in English only when you write in English.

**Can it tell me where a skill came from?**
Yes, if your installer kept a record. It reads what Claude Code plugins, `git clone`, `npx skills` and `gh skill` leave behind, and the card shows that repository or site. With no record it says "source unknown" and does not guess from the name, because a fake copy has the same name. The line tells you where the files came from, not that they are safe.

**Will a popular skill make my agent better?**
Not always. In December 2026 [RELAI tested six popular workflow skills](https://relai.ai/blog/1-2m-github-stars-6-skills-most-made-claude-code-codex-and-antigravity-worse) with four coding-agent setups. In 18 of the 24 pairs, the agent delivered fewer merge-ready bug fixes with the skill than without it. Two tied and four did better. The test was small (15 bug fixes, three runs each, nobody at the keyboard), so try a skill on your own work before you keep it. A usage card shows what a skill can do, not whether it helps you.

**How does it avoid onboarding the same skill twice?**
The Python helper `scripts/onboarding_state.py` records which skills already have cards: `check <skill>` prints `NEW`, `SEEN` or `SKIP`, and the agent runs `mark <skill>` after writing a card. Config, state and saved cards live in `~/.workbuddy/skill-onboarding/`.

**Does it work with skill-creator?**
Yes, and pairing is on by default. After you create or edit a skill, `skill-onboarding` runs a read-only probe and drafts the usage card so you can feed gaps back into the skill. Neither skill assigns a quality score.

## Related projects

More Agent Skills by [Yuzhang Zhong](https://github.com/yuzhang-zhong):

- [API-Guard](https://github.com/yuzhang-zhong/API-Guard): local OS keychain vault CLI and Agent Skill that keeps API keys out of `.env` files.
- [MovieCompanion.skill](https://github.com/yuzhang-zhong/MovieCompanion.skill): spoiler-free movie watch-along Agent Skill synced to SRT/VTT subtitles.
- [socialmedia-gpthalf](https://github.com/yuzhang-zhong/socialmedia-gpthalf): separates C2PA origin evidence, style signals, and reader reactions on public social posts.
