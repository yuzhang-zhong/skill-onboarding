<div align="center">

<img src="assets/logo.jpg" alt="skill-onboarding 标志" width="96" />

# skill-onboarding

**看看刚装好的技能，在你的机器上还能怎么用。**

[English](README.md) · **简体中文**

[![Python](https://img.shields.io/badge/状态脚本-Python_标准库-3776AB)](scripts/onboarding_state.py)
[![许可证](https://img.shields.io/badge/许可证-MIT-green)](LICENSE)

[安装试用](#安装试用) · [用法卡片](#用法卡片) · [三个案例](#三个已记录的案例) · [边界](#边界)

</div>

装完一个新的 AI 技能后，大家通常只记得它最显眼的那一个用途，剩下藏在长文档和参考文件里的本事却很少再翻出来。大多数宿主平时也只展示技能名称和一句简介，结果装了不少技能，用上的永远是最表面的一小块。

`skill-onboarding` 会通读整个技能说明，在不触碰任何危险操作的前提下，在你的本机跑一次安全检查，然后把真正好用的能力整理成一页能直接抄去用的速查卡。它只做**用法发现，不做质量打分**。阅读文档、执行探测和写卡都由 Agent 完成，仓库附带的小脚本只负责保存配置和已引导记录。

[刚装好的 Agent Skill，在这台电脑上到底能做什么？](https://yuzhang-zhong.github.io/skill-onboarding/zh/)

[50 个命令都注册了，为什么还是部分可用？](https://yuzhang-zhong.github.io/skill-onboarding/zh/#dependencies) 注册成功说明命令能被识别。原例的核心命令能用，OCR 和转换却缺系统工具。应在实际处理文件的电脑上复查。

## 安装试用

以 WorkBuddy 技能目录为例：

```bash
git clone https://github.com/yuzhang-zhong/skill-onboarding.git \
  ~/.workbuddy/skills/skill-onboarding
cd ~/.workbuddy/skills/skill-onboarding
python scripts/onboarding_state.py --help
```

换成你所用宿主的技能目录即可（比如 Claude Code 对应 `~/.claude/skills/`），保持技能文档和脚本在同一目录结构下。状态脚本只需要 Python 3 标准库；目标技能自身的依赖和宿主重载方式则因环境而异。

也可以用 GitHub CLI 或跨 Agent 的 Skills CLI 安装：

```bash
gh skill install yuzhang-zhong/skill-onboarding skill-onboarding
npx skills add https://github.com/yuzhang-zhong/skill-onboarding --skill skill-onboarding
```

装好后直接对 Agent 说：

> 对我刚用过的技能运行 skill-onboarding。读完全文，做一次安全的只读探测，给我一张卡，写出我可能没发现的能力。没能验证的部分请标清楚。

卡片默认输出中文，如需切到英文，在克隆目录运行：

```bash
python scripts/onboarding_state.py config set language en
```

<a id="给你一张卡不是再写一本手册"></a>
## 用法卡片

<a href="docs/pdf-card.svg"><img src="docs/pdf-card.svg" width="590" alt="仓库现有 PDF 用法卡的节选排版：保留部分可用的验证警告，并展示两项容易忽略的能力" /></a>

每张卡只回答五个问题：

| 部分 | 你会看到什么 |
| --- | --- |
| 状态 + 一句话说明 | 可用、部分可用还是未验证，以及具体原因 |
| 装自哪里 | 安装工具记下的仓库或网站，查不到就写「来源未知」 |
| 能干什么 | 明确的操作以及对应的产出 |
| 几个多半不知道的 | 可以直接复制的口令，打开容易漏掉的用法 |
| 记不住就存这句 | 最短、最顺手的一句提醒 |

上图是仓库已有 [PDF 卡片](examples/pdf.md)的排版节选，并非现场截图。原卡片里的受限提示同样值得留意：那次验证中核心命令跑通了，但本机没装 OCR 和格式转换的系统依赖。记录下来的样例用于展示写法，不保证这些工具在你的机器上全部就绪。这些样例写于卡片加上来源之前。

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

完整卡片保留在 `examples/` 中。本仓库不附带上述 PDF、编程或金融工具，也不构成任何投资建议。

## 怎么工作

1. 先定范围：可以是单个技能、功能很密的单个 CLI 工具，或者共用同一套底层服务的一组小技能。
2. 通读完整技能和参考文件，按需跑低成本只读检查（`--help`、状态查询、dry-run 或假数据测试）。
3. 整理成一张扫一眼就能看完的卡，把测通的和受阻的分开写清，尽量转成日常能直接说出口的口令。

如果同一个 CLI 被拆成十几个小技能，挨个写十几张零散卡片反而更乱。工具族卡会按「你想做什么」归类，并对照底层工具的能力清单指出还没封装进本地技能的空缺，缺工具或缺权限都会如实标出。

它也可以自然接在 `skill-creator` 后面：建完或改完一个技能后，跑一遍安全验证、出一张用法卡，再把暴露出的问题反哺回技能文档。这套配合默认开启，两边都不做质量打分。完整说明见 [`SKILL.md`](skills/skill-onboarding/SKILL.md)。

<a id="配置"></a>
<details>
<summary>配置项与避免重复引导</summary>

在仓库根目录执行，或通过脚本完整路径调用：

```bash
python scripts/onboarding_state.py config
python scripts/onboarding_state.py config set <key> <value>
python scripts/onboarding_state.py config reset
```

| 键 | 默认 | 作用 |
| --- | --- | --- |
| `language` | `zh` | 卡片语言：`zh`、`en` 或 `auto`（跟随你说话的语言） |
| `auto_trigger` | `true` | 首次使用后主动提示补一张卡 |
| `max_lines` | `40` | 单卡行数上限 |
| `family_max_lines` | `60` | 工具族卡行数上限 |
| `exclude` | `[]` | 跳过不处理的技能列表 |
| `pair_with_skill_creator` | `true` | 建完或改完技能后补做一次验证 |

查看和管理已引导过的技能：

```bash
python scripts/onboarding_state.py check pdf
python scripts/onboarding_state.py list --json
python scripts/onboarding_state.py new
```

查一个技能是从哪装的：

```bash
python scripts/onboarding_state.py source ~/.claude/skills/pdf
```

`check` 返回 `NEW`、`SEEN` 或 `SKIP`。标准顺序是先写卡，再调用 `mark <skill-name>` 记下来；需要重做时用 `reset <skill-name>` 或 `reset --all` 清空。所有命令都支持 `--json`，状态脚本本身不生成卡片。

无论技能装在哪个宿主目录，配置、状态和保存下来的卡片都放在 `~/.workbuddy/skill-onboarding/`。自动触发和协同流程由兼容 Agent 按文档执行，不会在系统里装后台常驻进程。

</details>

## 边界

- 探测坚持只读命令和合成假数据。会生成文件的技能，测试产物写到临时目录，跑完即删。做一次试用检查，绝不意味着获得了发消息、下单、改生产数据或暴露隐私的授权。
- 涉及真实外部写入或副作用的能力，停在准备好的请求前并标明「未执行」，除非宿主明确放行。
- 没测过的功能绝不写成「已验证」，同时把缺依赖、环境配置问题和工具自身报错区分清楚。
- 无论技能装在哪个宿主目录，配置、状态和卡片统一保存在 `~/.workbuddy/skill-onboarding/`。
- 行数上限（格式细则见 [`example.md`](example.md)）是防止写太长的天花板，不需要为了凑数硬填内容。

## 许可证

[MIT](LICENSE)。

## 常见问题

**技能自己有文档，skill-onboarding 还能多给什么？**
它会通读整个技能和引用的参考文件，在你的本机跑一次安全的只读探测，再写成一张用法卡：状态如何、能做什么、大多数人会漏掉什么，以及最值得记住的一句提示词。它只做用法发现，不做质量打分。

**探测会改文件或执行真实操作吗？**
不会留下改动。探测只用 `--help`、状态查询、dry-run 这类只读命令和合成假数据；遇到会生成文件的技能，测试产物写到临时目录，跑完即删。如果验证某项功能需要真实的外部操作，卡片会停在准备好的请求前并标明「未执行」，除非宿主规则明确放行。

**命令都注册了，为什么还是「部分可用」？**
注册成功只说明 CLI 能识别这个命令名。仓库记录的 PDF 例子里，50 个命令都已注册、核心命令也测通了，但那台电脑缺 OCR 和格式转换工具，所以卡片会如实写明，把缺失的工具和已验证的功能分开。

**怎么让卡片输出英文？**
卡片默认是中文。想固定输出英文，在技能目录运行 `python scripts/onboarding_state.py config set language en`。设为 `auto` 则跟随你说话的语言，只有你用英文交流时卡片才是英文。

**能看出一个技能是从哪装的吗？**
安装工具留了记录就能。它会读 Claude Code 插件、`git clone`、`npx skills` 和 `gh skill` 留下的记录，把仓库或网站写在卡片上。没有记录就写「来源未知」，不会从名字去猜，因为冒充的那份用的也是同一个名字。这一行只说明文件从哪来，不代表它安全。

**装了热门技能，Agent 就会更好用吗？**
不一定。2026 年 12 月，[RELAI 拿六个热门的流程类技能](https://relai.ai/blog/1-2m-github-stars-6-skills-most-made-claude-code-codex-and-antigravity-worse)和四种编程 Agent 配置做了测试。24 组搭配里有 18 组，装了技能之后能直接合并的修复反而变少，2 组持平，4 组变多。这个测试规模不大（15 个 bug，每个跑三次，全程没人参与），所以最好先在自己的活上试过再决定留不留。用法卡告诉你一个技能能做什么，不说明它对你有没有帮助。

**怎么避免同一个技能被重复引导？**
Python 小脚本 `scripts/onboarding_state.py` 会记下哪些技能已经出过卡：`check <skill>` 返回 `NEW`、`SEEN` 或 `SKIP`，Agent 写完卡后再运行 `mark <skill>`。配置、状态和保存的卡片都放在 `~/.workbuddy/skill-onboarding/`。

**能和 skill-creator 配合吗？**
能，而且默认开启。建完或改完一个技能后，`skill-onboarding` 会跑一次只读探测、起草用法卡，方便把暴露出的问题反哺回技能。两边都不做质量打分。

## 相关项目

[Yuzhang Zhong](https://github.com/yuzhang-zhong) 维护的其他 Agent Skills：

- [API-Guard](https://github.com/yuzhang-zhong/API-Guard)：把 API 密钥留在系统钥匙串、远离明文 `.env` 的 CLI 与 Agent Skill。
- [MovieCompanion.skill](https://github.com/yuzhang-zhong/MovieCompanion.skill)：按 SRT/VTT 播放时间轴防剧透的 AI 陪看电影搭子。
- [socialmedia-gpthalf](https://github.com/yuzhang-zhong/socialmedia-gpthalf)：把社媒帖子的 C2PA 来源证据、写作模式和读者反应分开判断的工具。
