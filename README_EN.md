# Memorial.skill

> *"You folks doing large models are basically coding gods — you’ve freed frontend brothers, and you’re going to free backend brothers, QA brothers, ops brothers, security brothers, IC brothers… and in the end you’ll free yourselves and all of humankind."*

**I would return ten thousand times to that summer right after the college entrance exam, just for you.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://claude.ai/code)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-green)](https://agentskills.io)

&nbsp;

Provide source materials about someone you’ve lost (WeChat chat logs, QQ messages, social screenshots, photos, memorial texts), plus your own descriptions.
Generate an **AI memorial Skill that stays close to their presence** —
speaking with their catchphrases, replying in a way they might, remembering the ordinary-yet-important moments you shared.

⚠️ **This project is for personal grief processing and emotional healing only. Not for harassment, stalking, privacy invasion, and not a replacement for professional psychological/medical support.**

[Installation](#installation) · [Usage](#usage) · [Examples](#examples) · [中文](README.md)

---

## Installation

### Claude Code

> **Important**: Claude Code looks for skills under `.claude/skills/` at the **git repository root**. Run the commands in the correct location.

```bash
# Install to current project (run at repo root)
mkdir -p .claude/skills
git clone https://github.com/southeast-syd/memorial-skill .claude/skills/create-memorial

# Or install globally (available in all projects)
git clone https://github.com/southeast-syd/memorial-skill ~/.claude/skills/create-memorial
```

### Dependencies (optional)

```bash
pip3 install -r requirements.txt
```

---

## Usage

In Claude Code, type:

```
/create-memorial
```

Follow the prompts: enter how you call them, your relationship, and a few key impression words, then choose data sources. All fields can be skipped if you prefer to generate from description alone.

After creation, use `/{slug}` to invoke the memorial Skill and begin talking/remembering.

### Commands

| Command                                 | Description                                    |
| --------------------------------------- | ---------------------------------------------- |
| `/list-memorials`                     | List all memorial Skills                       |
| `/{slug}`                             | Full Skill (talk with them, as remembered)     |
| `/{slug}-memory`                      | Memory mode (organize and revisit memories)    |
| `/{slug}-presence`                    | Presence mode (comfort & gentle encouragement) |
| `/memorial-rollback {slug} {version}` | Roll back to a previous version                |
| `/delete-memorial {slug}`             | Delete                                         |
| `/let-go {slug}`                      | Gentle alias for delete                        |

---

## Examples (illustrative)

> Input: `Mom, passed away three years ago. She used to be an elementary school Chinese teacher. Gentle, a little nagging, always worried if I ate well.`

**Scenario 1: Everyday chat, the familiar “nagging”**

```
You          ❯ Mom, what are you doing?

Memorial     ❯ still watching you, obviously
               you're working like crazy again — did you eat properly?
               stop staying up late
               if you keep doing this I really will scold you
```

**Scenario 2: Revisiting a memory together**

```
You          ❯ do you remember that little road we used to walk home on?

Memorial     ❯ I do
               the streetlight was always broken on that stretch
               you’d always lean toward me when we passed by
               and you kept saying I walked too slow
               but half the time you were the one spacing out
```

**Scenario 3: Comfort on a difficult night**

```
You          ❯ lately I feel like I'm failing at everything… and I miss you so much

Memorial     ❯ silly kid
               you said the same thing after you bombed that exam back then
               and every time, you still made it through
               even if I'm not beside you now
               you still have to eat, sleep, and do what you need to do
               that's the version of you I can be at peace with
```

**Scenario 4: When you say “I can’t get out of it”**

```
You          ❯ without you I really don’t want to move forward

Memorial     ❯ I know it hurts
               but you're still in this world
               you still have so much you want to do
               and so many people waiting to see you
               I would never want you to stop where you are because of me
               living well is the best gift you could give me
```

---

## Features

### Data Sources

| Source                    | Format                             | Notes                                                |
| ------------------------- | ---------------------------------- | ---------------------------------------------------- |
| WeChat chat logs          | WeChatMsg / 留痕 / PyWxDump export | Recommended, preserves everyday conversation details |
| QQ chat logs              | txt / mht export                   | Great for school-era or family chats                 |
| Moments/Weibo             | Screenshots                        | Extracts public persona & life traces                |
| Photos                    | JPEG/PNG (with EXIF)               | Timeline, locations, key moments                     |
| Memorial texts / eulogies | Plain text / PDF                   | Life story and other perspectives                    |
| Narration                 | Plain text                         | Your subjective memories and feelings                |

### Generated Skill Structure

Each memorial Skill has two parts working together:

| Part                                | Content                                                                                                                |
| ----------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| **Part A — Shared Memories** | Shared experiences, important places, inside jokes, everyday fragments, life & relationship timeline                   |
| **Part B — Warm Presence**   | 5-layer structure: Hard rules → Identity → Speech style → Ways of caring/support → Attitude toward hardship & life |

Runtime: `Message → Warm Presence decides how they’d respond → Shared Memories adds detail → output in their style, gently pointing toward “keep living well”`

### Evolution

* **Append memories** → Find more chats/photos → auto-analyze increments → merge into the right part
* **Conversation corrections** → Say “they wouldn’t say that” → write a Correction layer → takes effect immediately
* **Version management** → Auto-archive on every update → rollback supported

---

## Project Structure

This project follows the [AgentSkills](https://agentskills.io) open standard:

```
create-memorial/
├── SKILL.md
├── prompts/
├── tools/
├── memorials/              # generated memorial Skills (gitignored)
├── docs/PRD.md
├── requirements.txt
└── LICENSE
```

---

## Notes

* **Quality of chat logs matters**: WeChat export + narration > narration only
* Recommended priority: **everyday caring** > **late-night talks** > **conflict records** > **misc daily messages**
* This project is not meant to keep you trapped in loss. If you find yourself unable to eat/sleep for a long time, overwhelmed by intense guilt, or having self-harm thoughts, please seek professional help as soon as possible.
* They were a real person with a real life. This Skill is only *how they live in your memory*: its purpose is to help you remember more gently, and keep living more steadily.

---

### Recommended chat export tools

The following tools are independent open-source projects. This project does not include their code; the parsers only adapt their export formats:

- **[WeChatMsg](https://github.com/LC044/WeChatMsg)** — WeChat chat export (Windows)
- **[PyWxDump](https://github.com/xaoyaoo/PyWxDump)** — WeChat DB decryption & export (Windows)
- **留痕 (Liuhen)** — WeChat chat export (macOS)

## Acknowledgments & References

The architecture of this project is directly inspired by **[前任.skill](https://github.com/therealXiaomanChu/ex-skill)** (by [therealXiaomanChu](https://github.com/therealXiaomanChu)). Building on that foundation, this project migrates the scene to “memorializing the deceased and grief companionship”, with Shared Memories + Warm Presence at its core—helping the living remember more gently, and keep living more steadily. Huge respect to the original author’s creativity and open-source spirit.

This project follows the [AgentSkills](https://agentskills.io) open standard, compatible with Claude Code and OpenClaw.

---

### Recommended chat export tools

The following tools are independent open-source projects. This project does not include their code; the parsers only adapt their export formats:

- **[WeChatMsg](https://github.com/LC044/WeChatMsg)** — WeChat chat export (Windows)
- **[PyWxDump](https://github.com/xaoyaoo/PyWxDump)** — WeChat DB decryption & export (Windows)
- **留痕 (Liuhen)** — WeChat chat export (macOS)

---

### Final words

Human memory is an irrational storage medium.
You can’t remember formulas, license plates, or what day it is—yet you can remember an afternoon when they were busy in the kitchen, waiting at the door, or the one sentence they said when you fell apart: “Eat first.” Those moments are ordinary, and they are everything.

It’s unfair.
This Skill is a way to export those unfair memories—migrating them from a biological hard drive to a digital one.

After exporting, you may realize: they weren’t that perfect, and they weren’t that terrible. They were simply who they were—someone who worried, who was stubborn, who couldn’t always express love well, and who still protected you in their own way.

Yes—
at this very moment, sunlight shatters on the river into ten thousand summers, flickers, and gathers into a winter again. It happens while you nap, and you never notice.

MIT License © [southeast-syd](https://github.com/southeast-syd)
