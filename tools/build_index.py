#!/usr/bin/env python3
"""노트 목록.md를 다시 만든다. 노트를 더하거나 요지를 고친 뒤에 돌린다.

    python3 tools/build_index.py

모든 노트의 위치와 요지를 한 줄씩 모은 파일이다. 사이트에는 올라가지 않고
(content 밖에 있다), 어떤 내용이 어느 노트에 있는지 빨리 찾는 데 쓴다.
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")
SKIP = {"첨부", "widgets", ".obsidian", "private", "templates"}


def lead(text):
    m = re.search(r"> \[!abstract\][^\n]*\n((?:> [^\n]*\n?)+)", text)
    if not m:
        return ""
    return " ".join(line[2:].strip() for line in m.group(1).splitlines())


def position(text):
    m = re.search(r"^\*\*[^*]+\*\* (\d+)/\d+ ·", text, re.M)
    return int(m.group(1)) if m else 0


out = ["# 노트 목록", "", "`python3 tools/build_index.py`로 만든 파일이다. 손으로 고치지 않는다.", ""]
count = 0
for folder, dirs, files in sorted(os.walk(CONTENT)):
    dirs[:] = sorted(d for d in dirs if d not in SKIP)
    notes = []
    for name in files:
        if not name.endswith(".md"):
            continue
        with open(os.path.join(folder, name), encoding="utf-8") as f:
            text = f.read()
        notes.append((position(text), name[:-3], lead(text)))
    if not notes:
        continue
    rel = os.path.relpath(folder, CONTENT)
    out += [f"## {'첫 화면' if rel == '.' else rel}", ""]
    for _, title, summary in sorted(notes):
        out.append(f"- **{title}**: {summary}" if summary else f"- **{title}**")
        count += 1
    out.append("")

with open(os.path.join(ROOT, "노트 목록.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(out))
print(f"노트 {count}개를 적었다.")
