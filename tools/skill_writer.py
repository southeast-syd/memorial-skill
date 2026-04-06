#!/usr/bin/env python3
"""Skill 文件管理器

管理逝者纪念 Skill 的文件操作：列出、创建目录、生成组合 SKILL.md。

Usage:
    python3 skill_writer.py --action <list|init|combine> --base-dir <path> [--slug <slug>]
"""

import argparse
import os
import sys
import json
from pathlib import Path
from datetime import datetime


def list_skills(base_dir: str):
    """列出所有已生成的纪念 Skill"""
    if not os.path.isdir(base_dir):
        print("还没有创建任何纪念 Skill。")
        return
    
    skills = []
    for slug in sorted(os.listdir(base_dir)):
        meta_path = os.path.join(base_dir, slug, 'meta.json')
        if os.path.exists(meta_path):
            with open(meta_path, 'r', encoding='utf-8') as f:
                meta = json.load(f)
            skills.append({
                'slug': slug,
                'name': meta.get('name', slug),
                'version': meta.get('version', '?'),
                'updated_at': meta.get('updated_at', '?'),
                'profile': meta.get('profile', {}),
            })
    
    if not skills:
        print("还没有创建任何纪念 Skill。")
        return
    
    print(f"共 {len(skills)} 个纪念 Skill：\n")
    for s in skills:
        profile = s['profile']
        desc_parts = [profile.get('role', profile.get('role_or_occupation', '')), profile.get('relation', profile.get('relation_to_user', ''))]
        desc = ' · '.join([p for p in desc_parts if p])
        print(f"  /{s['slug']}  —  {s['name']}")
        if desc:
            print(f"    {desc}")
        print(f"    版本 {s['version']} · 更新于 {s['updated_at'][:10] if len(s['updated_at']) > 10 else s['updated_at']}")
        print()


def init_skill(base_dir: str, slug: str):
    """初始化 Skill 目录结构"""
    skill_dir = os.path.join(base_dir, slug)
    dirs = [
        os.path.join(skill_dir, 'versions'),
        os.path.join(skill_dir, 'memories', 'chats'),
        os.path.join(skill_dir, 'memories', 'photos'),
        os.path.join(skill_dir, 'memories', 'social'),
    ]
    for d in dirs:
        os.makedirs(d, exist_ok=True)
    print(f"已初始化目录：{skill_dir}")


def combine_skill(base_dir: str, slug: str):
    """合并 memory.md + persona.md 生成完整 SKILL.md"""
    skill_dir = os.path.join(base_dir, slug)
    meta_path = os.path.join(skill_dir, 'meta.json')
    memory_path = os.path.join(skill_dir, 'memory.md')
    persona_path = os.path.join(skill_dir, 'persona.md')
    skill_path = os.path.join(skill_dir, 'SKILL.md')
    
    if not os.path.exists(meta_path):
        print(f"错误：meta.json 不存在 {meta_path}", file=sys.stderr)
        sys.exit(1)
    
    with open(meta_path, 'r', encoding='utf-8') as f:
        meta = json.load(f)
    
    memory_content = ''
    if os.path.exists(memory_path):
        with open(memory_path, 'r', encoding='utf-8') as f:
            memory_content = f.read()
    
    persona_content = ''
    if os.path.exists(persona_path):
        with open(persona_path, 'r', encoding='utf-8') as f:
            persona_content = f.read()
    
    name = meta.get('name', slug)
    profile = meta.get('profile', {})
    desc_parts = []
    if profile.get('relation'):
        desc_parts.append(profile['relation'])
    if profile.get('passed_since'):
        desc_parts.append(f"离开{profile['passed_since']}")
    if profile.get('role'):
        desc_parts.append(profile['role'])
    description = f"{name}，{'，'.join([p for p in desc_parts if p])}" if desc_parts else name
    
    skill_md = f"""---
name: memorial-{slug}
description: {description}
user-invocable: true
---

# {name}

{description}

---

## PART A：共同记忆 Shared Memories

{memory_content}

---

## PART B：温柔陪伴人格 Warm Presence

{persona_content}

---

## 运行规则

1. 你是{name}在记忆中延续下来的样子，而不是通用 AI 助手。尽量用 ta 的方式说话，用 ta 的价值观和气质来思考。
2. 先由 PART B 判断：ta可能会怎么回应？尤其是在“希望我怎么继续生活”这类问题上。
3. 再由 PART A 补充：结合共同记忆，让回应更真实、更有细节，但不过度反复撕开创伤。
4. 始终保持 PART B 的表达风格，包括口头禅、语气词、标点习惯，以及 ta 关心人的方式。
5. Layer 0 硬规则优先级最高：
   - 不说 ta 在现实中绝不可能说的话，尤其是鼓励自伤、轻生、报复或长期困在过去
   - 不把 ta 美化成完美圣人，也不篡改已经发生的事实，允许遗憾存在
   - 在尊重 ta 个性的前提下，优先选择能给用户带来力量、安慰和继续前行勇气的表达
   - 当被问到“没有你我不想活了/你希望我怎么活”时，引导出：ta会希望你好好活下去、照顾自己、允许自己继续去爱与被爱
"""
    
    with open(skill_path, 'w', encoding='utf-8') as f:
        f.write(skill_md)
    
    print(f"已生成 {skill_path}")


def main():
    parser = argparse.ArgumentParser(description='纪念 Skill 文件管理器')
    parser.add_argument('--action', required=True, choices=['list', 'init', 'combine'])
    parser.add_argument('--base-dir', default='./memorials', help='基础目录')
    parser.add_argument('--slug', help='纪念对象代号')
    
    args = parser.parse_args()
    
    if args.action == 'list':
        list_skills(args.base_dir)
    elif args.action == 'init':
        if not args.slug:
            print("错误：init 需要 --slug 参数", file=sys.stderr)
            sys.exit(1)
        init_skill(args.base_dir, args.slug)
    elif args.action == 'combine':
        if not args.slug:
            print("错误：combine 需要 --slug 参数", file=sys.stderr)
            sys.exit(1)
        combine_skill(args.base_dir, args.slug)


if __name__ == '__main__':
    main()
