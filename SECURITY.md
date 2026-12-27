# Security Policy

## Reporting a problem

Please open an issue at https://github.com/yuzhang-zhong/skill-onboarding/issues.
If the details should not be public, open an issue that only asks for a private way to reach me and leave the details out. I'll reply there.

Fixes go to the `main` branch; only the latest release is supported.

## What the plugin does on your machine

Skill Onboarding is a Markdown skill plus two Python scripts under `skills/skill-onboarding/scripts/`. They use only the Python standard library.

- **Reads:** the skill folders it is asked about, the list of installed skills in `~/.workbuddy/skills` and `~/.claude/skills`, and install records that say where a skill came from (`skills-lock.json`, `~/.agents/.skill-lock.json`, `~/.claude/plugins`).
- **Writes:** its own state, settings and cards under `~/.workbuddy/skill-onboarding/` (`state.json`, `config.json`, `cards/`). Nothing else.
- **Network:** none. The scripts make no network requests and send no telemetry.

## Probes

To find out what another skill can do, the skill asks your coding agent to run that skill's cheapest side-effect-free command, such as `--help`, a dry run, or a self-check. That runs the other skill's code with your permissions, so only onboard skills you trust. The skill tells the agent not to delete files, send messages, place orders, change settings or touch production data, and to stop at building the arguments for anything that only writes. Its one exception: a probe of a chat tool may post in a conversation of three people or fewer.

Your coding agent reads what the probes print, so that output goes wherever the agent sends its context, for example to the model provider you use.
