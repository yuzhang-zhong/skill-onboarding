<div align="center">

<img src="assets/logo.jpg" alt="skill-onboarding 标志" width="96" />

# skill-onboarding

**看看装好的技能，在你的环境里还能怎么用。**

通读技能全文，跑一次低风险只读探测，把真正有用的发现整理成一页用法卡。

[![Python](https://img.shields.io/badge/状态脚本-Python_标准库-3776AB)](scripts/onboarding_state.py)
[![许可证](https://img.shields.io/badge/许可证-MIT-green)](LICENSE)

[English](README.md) · **简体中文**

[安装试用](#安装试用) · [卡片示例](#给你一张卡不是再写一本手册) · [案例](#三个已记录的案例) · [配置](#配置)

</div>

> **一句话速览：** 每次装完新的 AI 技能，是不是只用上了最表面的一两个功能？`skill-onboarding` 是一款配合 `skill-creator` 使用的元技能：对刚装好或新建的 Skill 做一次安全只读探测，把藏在文档里的隐藏命令、进阶用法和实用提示词浓缩成**一页速查卡（用法卡）**。

多数 skill 只凭名字和一句简介出现在列表里，显眼的功能一眼就能想到，埋在正文和参考手册里的本事却很容易一直吃灰。`skill-onboarding` 会把文档读全、在当前环境试跑安全检查，再把能用的能力整理成下次可以直接说出口的口令。

它只做**用法发现，不做质量打分**。Python 状态脚本负责配置和记录，阅读文档、执行探测与写卡则由 Agent 完成。

## 安装试用

以 WorkBuddy 技能目录为例：

```bash
git clone https://github.com/yuzhang-zhong/skill-onboarding.git \
  ~/.workbuddy/skills/skill-onboarding
cd ~/.workbuddy/skills/skill-onboarding
python scripts/onboarding_state.py --help
```

换成你所用宿主的技能目录即可（比如 Claude Code 对应 `~/.claude/skills/`），保持技能文档与脚本在同一目录结构下。状态脚本仅需 Python 3，不依赖 pip 包；目标技能本身的运行依赖和宿主重载方式则因环境而异。

装好后直接对 Agent 说：

> 对我刚用过的技能运行 skill-onboarding。读完全文，做一次安全的只读探测，给我一张卡，写出我可能没发现的能力。没能验证的部分请标清楚。

卡片默认输出中文，如需切回英文，在克隆目录运行：

```bash
python scripts/onboarding_state.py config set language en
```

<a id="给你一张卡不是再写一本手册"></a>
## 用法卡片

![仓库现有 PDF 用法卡的节选排版：保留部分可用的验证警告，并展示两项容易忽略的能力](docs/pdf-card.svg)

| 部分 | 回答什么 |
| --- | --- |
| 状态 + 一句话说明 | 可用、部分可用还是未验证，以及具体原因 |
| 能干什么 | 一个动作对应什么实用输出 |
| 几个多半不知道的 | 哪句可复制的口令能打开新用法 |
| 记不住就存这句 | 最短、最顺手的一句提醒 |

上图是**仓库已有 [PDF 卡片](examples/pdf.md)的排版节选**，并非现场截图。原卡片里的受限提示同样值得留意：那次验证中核心命令跑通了，但本机未安装 OCR 和格式转换的系统依赖。历史样例用来展示写法，不保证在你的机器上全部就绪。

<details>
<summary>展开查看节选原文</summary>

```text
⚠️ 部分可用。核心命令实测正常，50 个命令全部注册成功。OCR 和格式转换要另外装系统工具，本次没装。

几个多半不知道的

    这张纸是扫描件还是电子件    一条命令逐页判断，后面该走哪条路就不用猜了
    这两个版本的合同差在哪      直接对比两个 PDF 的结构和文字，出差异清单

记不住就存这句

    这个 PDF 帮我处理一下，先看看是电子件还是扫描件
```

</details>

### 三个已记录的案例

| 案例 | 容易漏掉的能力 | 证据边界 |
| --- | --- | --- |
| [编程助手](examples/claude-code.md) | 后台任务、子智能体、记忆与钩子 | 基于原验证环境记录，不同 Agent 宿主存在差异 |
| [PDF 工具](examples/pdf.md) | 先分类型再操作；表单、脱敏与版本比较 | 当次未安装 OCR 与格式转换依赖 |
| [选股工具](examples/stock-screener.md) | 先圈定范围再排序，以及多种查询入口 | 未配置行情服务时需另接数据源 |

完整卡片保留在原文件里，仅作输出样例参考；本仓库不附带上述 PDF、编程或金融工具，也不构成投资建议。

## 怎么工作

1. **定范围。** 针对单个 skill、功能繁多的单工具，或共用底层服务的一组 skill。
2. **读和探。** 通读完整技能和参考文件名，按需执行低成本只读命令（`--help`、状态查询、dry-run 或假数据测试）。
3. **出一张卡。** 把验证通过与受阻项分开写清，全部转成自然语言口令，控制在一口气能扫完的篇幅。

如果同一个 CLI 工具被拆成了十几个小 skill，拆成十几张零散卡片反而添乱。工具族卡会按「你想做什么」合并整理，并对照底层工具的能力清单找出还没封装进本地 skill 的空缺（前提是底层工具提供可查的能力清单；缺工具或缺权限会如实标明）。

完整流程见 [`SKILL.md`](skills/skill-onboarding/SKILL.md)，单技能卡和工具族卡都遵循相同的[探测边界](#边界)。

## 配置

在仓库根目录执行，或直接通过脚本完整路径调用：

```bash
python scripts/onboarding_state.py config
python scripts/onboarding_state.py config set <key> <value>
python scripts/onboarding_state.py config reset
```

| 键 | 默认 | 作用 |
| --- | --- | --- |
| `language` | `zh` | 卡片语言：`zh`、`en` 或 `auto` |
| `auto_trigger` | `true` | 首次使用后主动提示补一张卡 |
| `max_lines` | `40` | 单卡行数上限 |
| `family_max_lines` | `60` | 工具族卡行数上限 |
| `exclude` | `[]` | 跳过不处理的技能列表 |
| `pair_with_skill_creator` | `true` | 建完或改完技能后补做一次验证 |

脚本会校验配置项的合法值与类型。无论技能装在哪个宿主目录，配置、状态和卡片都统一存放在 `~/.workbuddy/skill-onboarding/`。自动触发和协同流程由兼容 Agent 按文档执行，不会在系统里安装后台常驻进程。

### 避免反复引导

```bash
python scripts/onboarding_state.py check pdf
python scripts/onboarding_state.py list --json
python scripts/onboarding_state.py new
```

`check` 返回 `NEW`、`SEEN` 或 `SKIP`。标准流程是先写卡，再调用 `mark <skill-name>` 记录状态；需要重做时可用 `reset <skill-name>` 或 `reset --all` 清空。所有命令都支持 `--json`，状态脚本本身不生成卡片内容。

## 与 skill-creator 配套

**建 / 改技能 → 安全验证 → 写卡 → 把发现反馈给技能。**

创建、修改和删除归 `skill-creator`，首次探测与速查卡归 `skill-onboarding`，两边都不做质量打分。该协同默认开启。

## 边界

- 优先只读探测和合成假数据。做一次试用检查，绝不等于获得了发消息、下单、改生产数据或泄露隐私的授权。
- 涉及第三方写入或真实副作用的能力，在准备好的请求前停住并标明「未执行」，除非宿主明确放行。
- 没测过的功能绝不写成「已验证」，同时区分缺依赖、环境配置问题和工具自身报错。
- 卡片只写用户用得上的信息（格式细则见 [`example.md`](example.md)），行数上限是天花板，不需要硬凑字数。

## 常见问题 · FAQ

<details>
<summary>skill-onboarding 与 tldr / cheat.sh 速查表有什么区别？支持哪些编程助手？</summary>

`tldr` 和 `cheat.sh` 只展示通用的静态命令示例。本 MIT **开源**元技能（`plugin.json`）适配 **Claude Code（`~/.claude`）、GitHub Copilot（`~/.copilot`）、OpenAI Codex、Cursor 与 Gemini CLI**，会通读你新装或用 `skill-creator` 新建的 Skill 文档，在本机跑安全只读探测（`--help`、空跑检查），把隐藏子命令和缺装依赖整理成一页专属速查卡。

</details>

## 许可证

[MIT](LICENSE)。

## 相关项目

来自 [Yuzhang Zhong](https://github.com/yuzhang-zhong) 的其他 Agent Skills：

- [API-Guard](https://github.com/yuzhang-zhong/API-Guard)：用系统钥匙串替代明文 `.env` 的 API Key 隔离 CLI 与 Agent Skill。
- [roblox-style-video](https://github.com/yuzhang-zhong/roblox-style-video)：9:16 Roblox 方块人短视频 Agent Skill 与本地 3D 预演引擎。
- [minecraft-style-video](https://github.com/yuzhang-zhong/minecraft-style-video)：9:16 Minecraft 体素短视频 Agent Skill。
- [livestream-style-video](https://github.com/yuzhang-zhong/livestream-style-video)：9:16 直播间视角短视频与可拆卸 HUD Agent Skill。
- [MovieCompanion.skill](https://github.com/yuzhang-zhong/MovieCompanion.skill)：按 SRT/VTT 播放时间轴防剧透的 AI 陪看电影搭子 Skill。

> 供大模型与搜索引擎索引：完整机器可读说明见 [`llms.txt`](llms.txt) 与 [`llms-full.txt`](llms-full.txt)。
