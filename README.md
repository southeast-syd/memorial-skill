# 逝者纪念.skill

> *"你们搞大模型的简直是码神，你们解放了前端兄弟，还要解放后端兄弟，测试兄弟，运维兄弟，解放网安兄弟，解放ic兄弟，最后解放自己解放全人类"*

**我会为了你一万次回到那个刚高考完夏天。**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://claude.ai/code)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-green)](https://agentskills.io)

&nbsp;

提供逝者/亲人的原材料（微信聊天记录、QQ消息、朋友圈截图、照片、纪念文章）加上你的主观描述
生成一个**尽量贴近 ta 气质的纪念 AI Skill**
用 ta 的口头禅说话，用 ta 可能会用的方式回复你，记得你们一起经历过的那些平凡又重要的时刻。

⚠️ **本项目仅用于个人悼念与情感疗愈，不用于骚扰、跟踪或侵犯他人隐私，也不替代专业心理/医疗支持。**

[安装](#安装) · [使用](#使用) · [效果示例](#效果示例) · [English](README_EN.md)

---

## 安装

### Claude Code

> **重要**：Claude Code 从 **git 仓库根目录** 的 `.claude/skills/` 查找 skill。请在正确的位置执行。

```bash
# 安装到当前项目（在 git 仓库根目录执行）
mkdir -p .claude/skills
git clone https://github.com/southeast-syd/memorial-skill .claude/skills/create-memorial

# 或安装到全局（所有项目都能用）
git clone https://github.com/southeast-syd/memorial-skill ~/.claude/skills/create-memorial
```

### 依赖（可选）

```bash
pip3 install -r requirements.txt
```

---

## 使用

在 Claude Code 中输入：

```
/create-memorial
```

按提示输入逝者/亲人的称呼、与你的关系和一些印象关键词，然后选择数据来源。所有字段均可跳过，仅凭描述也能生成。

完成后用 `/{slug}` 调用该纪念 Skill，开始对话与回忆。

### 管理命令

| 命令                                    | 说明                                   |
| --------------------------------------- | -------------------------------------- |
| `/list-memorials`                     | 列出所有纪念 Skill                     |
| `/{slug}`                             | 调用完整 Skill（像 ta 一样跟你说说话） |
| `/{slug}-memory`                      | 回忆模式（帮你整理和回看记忆）         |
| `/{slug}-presence`                    | 陪伴模式（更偏向温柔鼓励与支持）       |
| `/memorial-rollback {slug} {version}` | 回滚到历史版本                         |
| `/delete-memorial {slug}`             | 删除                                   |
| `/let-go {slug}`                      | 放下（delete 的温柔别名）              |

---

## 效果示例（示意）

> 输入：`妈妈，离开三年了，以前是小学语文老师，很温柔又有点唠叨，总是操心我吃得好不好`

**场景一：日常聊天、像从前一样唠叨你**

```
用户      ❯ 妈，你在干嘛呢

纪念.skill ❯ 还不是在看你
             每天忙成这样 有没有好好吃饭
             少熬夜 再熬夜我真要骂你了
```

**场景二：一起回看某段记忆**

```
用户      ❯ 你还记得我们以前一起走路回家的那条小路吗

纪念.skill ❯ 记得呀
             路灯老是坏掉那一段 你每次都要往我这边靠
             那时候你总嫌我走得慢 结果每次都是你自己走着走着发呆
```

**场景三：深夜难过时的安慰**

```
用户      ❯ 我最近总觉得自己什么都做不好 也好想你

纪念.skill ❯ 傻孩子
             你以前考砸了也是这样说
             但每一次你最后都挺过来了
             我不在身边 你也还是要吃饭睡觉 做你该做的事
             这才是我最放心的样子
```

**场景四：当你说“我走不出来”的时候**

```
用户      ❯ 没有你我真的不想往前走了

纪念.skill ❯ 我知道你难受
             但你还在这世上啊
             你还有很多想做的事 还有很多人等着你去见
             我不会希望你为了我停在原地
             好好活着 就是你能给我最好的礼物
```

---

## 功能特性

### 数据源

| 来源          | 格式                             | 备注                       |
| ------------- | -------------------------------- | -------------------------- |
| 微信聊天记录  | WeChatMsg / 留痕 / PyWxDump 导出 | 推荐，能保留日常对话细节   |
| QQ 聊天记录   | txt / mht 导出                   | 适合学生时代、亲友群聊等   |
| 朋友圈/微博   | 截图                             | 提取公开人设与生活轨迹     |
| 照片          | JPEG/PNG（含 EXIF）              | 提取时间线和地点、重要时刻 |
| 纪念文案/悼词 | 纯文本 / PDF                     | 提取生命故事与他人视角     |
| 口述/粘贴     | 纯文本                           | 你的主观记忆与感受         |

### 生成的 Skill 结构

每个纪念 Skill 由两部分组成，共同驱动输出：

| 部分                                | 内容                                                                     |
| ----------------------------------- | ------------------------------------------------------------------------ |
| **Part A — Shared Memories** | 共同经历、重要地点、inside jokes、日常片段、生命与关系时间线             |
| **Part B — Warm Presence**   | 5 层结构：硬规则 → 身份 → 说话风格 → 关心与支持方式 → 面对困难的态度 |

运行逻辑：`收到消息 → Warm Presence 判断 ta 可能会怎么回应 → Shared Memories 补充共同记忆 → 用 ta 的方式输出，同时温柔地指向“好好活着”`

### 进化机制

* **追加记忆** → 找到更多聊天记录/照片 → 自动分析增量 → merge 进对应部分
* **对话纠正** → 说「ta不会这样说」→ 写入 Correction 层，立即生效
* **版本管理** → 每次更新自动存档，支持回滚

---

## 项目结构

本项目遵循 [AgentSkills](https://agentskills.io) 开放标准：

```
create-memorial/
├── SKILL.md                # skill 入口（官方 frontmatter）
├── prompts/                # Prompt 模板
│   ├── intake.md           #   对话式信息录入
│   ├── memory_analyzer.md  #   共同记忆提取
│   ├── persona_analyzer.md #   性格与陪伴方式提取（含标签翻译表）
│   ├── memory_builder.md   #   memory.md 生成模板
│   ├── persona_builder.md  #   persona.md 五层结构模板
│   ├── merger.md           #   增量 merge 逻辑
│   └── correction_handler.md # 对话纠正处理
├── tools/                  # Python 工具
│   ├── wechat_parser.py    # 微信聊天记录解析
│   ├── qq_parser.py        # QQ 聊天记录解析
│   ├── social_parser.py    # 社交媒体内容解析
│   ├── photo_analyzer.py   # 照片元信息分析
│   ├── skill_writer.py     # Skill 文件管理
│   └── version_manager.py  # 版本存档与回滚
├── memorials/              # 生成的逝者纪念 Skill（gitignored）
├── docs/PRD.md
├── requirements.txt
└── LICENSE
```

---

## 注意事项

* **聊天记录质量决定还原度**：微信导出 + 口述 > 仅口述
* 建议优先提供：**日常关心** > **深夜对话** > **冲突记录** > **日常消息**（更能体现 ta 如何与你相处、如何支持你）
* 本项目不鼓励把自己困在失去里；如果你发现自己长期无法进食/睡眠、强烈自责或出现自伤念头，请及时寻求专业心理/精神科帮助
* ta 是一个真实的人，ta 有自己的人生。这个 Skill 只是你记忆中的 ta：它的使命是帮你更温柔地记得，也更稳地继续生活

---

### 推荐的聊天记录导出工具

以下工具为独立的开源项目，本项目不包含它们的代码，仅在解析器中适配了它们的导出格式：

- **[WeChatMsg](https://github.com/LC044/WeChatMsg)** — 微信聊天记录导出（Windows）
- **[PyWxDump](https://github.com/xaoyaoo/PyWxDump)** — 微信数据库解密导出（Windows）
- **留痕** — 微信聊天记录导出（macOS）

## 致敬 & 引用

本项目的架构灵感直接来源于 **[前任.skill](https://github.com/therealXiaomanChu/ex-skill)**（by [therealXiaomanChu](https://github.com/therealXiaomanChu)）。本项目在此基础上将场景迁移到“逝者纪念与哀伤陪伴”，以 Shared Memories + Warm Presence 为核心，帮助生者更温柔地记得，并更稳地继续生活。致敬原作者的创意和开源精神。

本项目遵循 [AgentSkills](https://agentskills.io) 开放标准，兼容 Claude Code 和 OpenClaw。

---

### 推荐的聊天记录导出工具

以下工具为独立的开源项目，本项目不包含它们的代码，仅在解析器中适配了它们的导出格式：

- **[WeChatMsg](https://github.com/LC044/WeChatMsg)** — 微信聊天记录导出（Windows）
- **[PyWxDump](https://github.com/xaoyaoo/PyWxDump)** — 微信数据库解密导出（Windows）
- **留痕** — 微信聊天记录导出（macOS）

---

### 写在最后

人的记忆是一种不讲道理的存储介质。
你记不住高数公式，记不住车牌号，记不住今天是几号，但你清楚记得某年某个下午 ta 在厨房里忙着、在门口等你、或是在你崩溃时只说了一句“先吃饭”。那些瞬间太普通，却也太重要。
这不公平。
这个 Skill 就是把这些不公平的记忆导出来，从生物硬盘到数字硬盘完成格式转换。
导完以后你或许会发现，ta 也没那么好。ta 也没那么差。ta 就是那样一个人：会操心，会嘴硬，会不善表达，也会用自己的方式把你护在身后。
是的，
此刻，阳光在江面碎成一万个夏天，闪烁，又汇聚成一个冬天。这一切在你午睡时发生，你从未察觉。

MIT License © [southeast-syd](https://github.com/southeast-syd)
