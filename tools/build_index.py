#!/usr/bin/env python3
"""노트 목록.md와 폴더 목차(index.md)를 다시 만든다. 노트를 더하거나 요지를 고친 뒤에 돌린다.

    python3 tools/build_index.py

노트 목록.md는 모든 노트의 위치와 요지를 한 줄씩 모은 파일이다. 사이트에는 올라가지 않고
(content 밖에 있다), 어떤 내용이 어느 노트에 있는지 빨리 찾는 데 쓴다.

폴더 목차는 사이트에서 과목이나 단원 폴더를 눌렀을 때 보이는 쪽이다. Quartz가 저절로 붙이는
목록은 고친 날짜 순이라 순서가 뒤섞이므로, 그것은 감추고(custom.scss의 folder-toc) 여기서
수업 순서대로 적은 목차를 대신 둔다.
- 과목 폴더: 지도 노트, 그다음 0, 1, 2, … 단원. `과목/지도` 태그는 탐색기 순서에 쓰이므로 둔다.
- 단원 폴더: 노트 끝 줄의 `**3 정준** 5/13`의 번호 순서. 번호가 없는 노트(0 큰 그림)는 제목 순서.
  단원 목차는 unlisted라서 검색, 그래프, 탐색기에는 나오지 않는다.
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
    # 따로 한 줄을 차지한 식($$ … $$)은 목록에서 문장 안의 식으로 되돌린다.
    flat = " ".join(line[2:].strip() for line in m.group(1).splitlines())
    flat = re.sub(r"\$\$\s*(.*?)\s*\$\$", r"$\1$", flat)
    return re.sub(r"\$ (?=(?:이|을|를|은|는|가|의|에|에서|에서는|로|으로|와|과|도)[ ,.]|이다|이고|이며)", "$", flat)


def position(text):
    m = re.search(r"^\*\*[^*]+\*\* (\d+)/\d+ ·", text, re.M)
    return int(m.group(1)) if m else 0


out = ["# 노트 목록", "", "`python3 tools/build_index.py`로 만든 파일이다. 손으로 고치지 않는다.", ""]
count = 0
SUBJECTS = []  # (과목 이름, [(단원 폴더 이름, [(번호, 노트 제목)])])
for folder, dirs, files in sorted(os.walk(CONTENT)):
    dirs[:] = sorted(d for d in dirs if d not in SKIP)
    notes = []
    for name in files:
        if not name.endswith(".md") or (name == "index.md" and folder != CONTENT):
            continue
        with open(os.path.join(folder, name), encoding="utf-8") as f:
            text = f.read()
        notes.append((position(text), name[:-3], lead(text)))
    if not notes:
        continue
    rel = os.path.relpath(folder, CONTENT)
    parts = rel.split(os.sep)
    if len(parts) == 2 and re.match(r"\d+ ", parts[1]):
        subject = next((x for x in SUBJECTS if x[0] == parts[0]), None)
        if subject is None:
            subject = (parts[0], [])
            SUBJECTS.append(subject)
        subject[1].append((parts[1], sorted((n, t) for n, t, _ in notes)))
    out += [f"## {'첫 화면' if rel == '.' else rel}", ""]
    for _, title, summary in sorted(notes):
        out.append(f"- **{title}**: {summary}" if summary else f"- **{title}**")
        count += 1
    out.append("")

with open(os.path.join(ROOT, "노트 목록.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(out))


def unit_number(name):
    return int(name.split(" ", 1)[0])


def write_if_changed(path, text):
    old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
    if old != text:
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)


GENERATED = "%% python3 tools/build_index.py로 만든 목차이다. 손으로 고치지 않는다. %%"
for subject, units in SUBJECTS:
    units.sort(key=lambda u: unit_number(u[0]))
    lines = [
        "---",
        f'title: "{subject}"',
        "tags:",
        f"  - {subject}/지도",
        "cssclasses:",
        "  - folder-toc",
        "---",
        "",
        GENERATED,
        "",
        f"[[{subject} 지도]]에서 시작한다. 단원은 수업 순서대로 놓았다.",
        "",
    ]
    for unit, unit_notes in units:
        lines.append(f"- [[{subject}/{unit}/index|{unit}]] ({len(unit_notes)}개)")
        unit_lines = [
            "---",
            f'title: "{unit}"',
            "unlisted: true",
            "cssclasses:",
            "  - folder-toc",
            "---",
            "",
            GENERATED,
            "",
            f"[[{subject}/index|{subject}]] · [[{subject} 지도]]",
            "",
        ]
        unit_lines += [f"{i}. [[{title}]]" for i, (_, title) in enumerate(unit_notes, 1)]
        write_if_changed(os.path.join(CONTENT, subject, unit, "index.md"), "\n".join(unit_lines) + "\n")
    write_if_changed(os.path.join(CONTENT, subject, "index.md"), "\n".join(lines) + "\n")

print(f"노트 {count}개를 적었다. 과목 {len(SUBJECTS)}개의 폴더 목차를 고쳤다.")
