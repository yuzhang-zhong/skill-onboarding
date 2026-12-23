#!/usr/bin/env python3
"""查一个 skill 是从哪装的。只用标准库，只读。

只认安装工具自己留下的记录，查不到就返回 None，不从名字、作者或正文里猜。
记录说明"当时从哪装的"，不证明文件之后没被改过。
"""

import configparser
import json
import os
import re

HOME = os.path.expanduser("~")


def read_json(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def tidy(raw):
    """统一成 host/owner/repo，并去掉网址里可能带的账号和令牌。"""
    text = str(raw or "").strip()
    text = re.sub(r"^[^/@:]+@([^:/]+):", r"\1/", text)  # git@host:owner/repo
    text = re.sub(r"^[a-z+]+://(?:[^/@]*@)?", "", text)
    text = re.split(r"[?#]", text)[0].rstrip("/")
    return text[:-4] if text.endswith(".git") else text


def repo_or_url(entry):
    """安装记录里的来源：GitHub 写成 owner/repo，其他写成网址。"""
    if entry.get("url") or entry.get("sourceUrl"):
        return tidy(entry.get("url") or entry["sourceUrl"])
    repo = entry.get("repo") or entry.get("source") or ""
    kind = entry.get("sourceType") or entry.get("source")
    return tidy("https://github.com/" + repo if kind == "github" else repo)


def ancestors(path):
    while os.path.dirname(path) != path:
        path = os.path.dirname(path)
        yield path


def from_skills_cli(skill_dir):
    """npx skills：项目里的 skills-lock.json，或用户级的 .skill-lock.json。"""
    name = os.path.basename(skill_dir)

    def entry(lock):
        skills = read_json(lock).get("skills")
        found = skills.get(name) if isinstance(skills, dict) else None
        return found if isinstance(found, dict) else None

    for folder in ancestors(skill_dir):
        found = entry(os.path.join(folder, "skills-lock.json"))
        if found:
            return repo_or_url(found)
    # 用户级记录只管主目录下的 ~/.claude、~/.agents 这类目录，不管项目里的同名 skill
    first = os.path.relpath(skill_dir, HOME).split(os.sep)[0]
    if first == ".." or not first.startswith("."):
        return ""
    state = os.environ.get("XDG_STATE_HOME")
    lock = os.path.join(state, "skills") if state else os.path.join(HOME, ".agents")
    found = entry(os.path.join(lock, ".skill-lock.json"))
    return repo_or_url(found) if found else ""


def from_claude_plugin(skill_dir):
    """Claude Code 插件：装在哪个目录，来自哪个插件市场。"""
    base = os.path.join(HOME, ".claude", "plugins")
    folders = set(ancestors(skill_dir))
    plugins = read_json(os.path.join(base, "installed_plugins.json")).get("plugins")
    for key, installs in (plugins or {}).items():
        if any(isinstance(i, dict) and i.get("installPath") in folders for i in installs):
            market = read_json(os.path.join(base, "known_marketplaces.json")).get(key.rpartition("@")[2])
            return repo_or_url((market or {}).get("source") or {})
    return ""


def from_git(skill_dir):
    """git clone：只看 skill 目录自己的 .git，上层目录的仓库可能是用户自己的。"""
    config = configparser.ConfigParser(strict=False, interpolation=None, allow_no_value=True)
    try:
        config.read(os.path.join(skill_dir, ".git", "config"), encoding="utf-8")
        return tidy(config.get('remote "origin"', "url", fallback=""))
    except (configparser.Error, UnicodeDecodeError):
        return ""


def from_gh_skill(skill_dir):
    """gh skill：写在 SKILL.md 开头的 metadata 里。文件自己也能这么写，所以只算自述。"""
    try:
        with open(os.path.join(skill_dir, "SKILL.md"), "r", encoding="utf-8") as f:
            text = f.read()
    except (OSError, UnicodeDecodeError):
        return ""
    head = re.match(r"---\r?\n(.*?)\r?\n---", text, re.S)
    found = re.search(r"^\s+github-repo:\s*[\"']?([^\"'\s]+)", head.group(1), re.M) if head else None
    return tidy(found.group(1)) if found else ""


# (记录是谁留下的, 怎么查, 是不是 skill 文件自己说的)
# 前两种认具体目录，npx skills 只认名字，所以排在后面
RECORDS = [
    ("Claude Code plugin marketplace", from_claude_plugin, False),
    ("git clone", from_git, False),
    ("npx skills", from_skills_cli, False),
    ("gh skill", from_gh_skill, True),
]


def find_source(skill_dir):
    """返回 {"source", "recorded_by", "self_reported"}，没有记录时返回 None。"""
    given = os.path.abspath(skill_dir)
    for recorded_by, look, self_reported in RECORDS:
        # 目录可能是软链接：先按装的位置查，再按真实位置查
        source = look(given) or look(os.path.realpath(given))
        if source:
            return {"source": source, "recorded_by": recorded_by, "self_reported": self_reported}
    return None
