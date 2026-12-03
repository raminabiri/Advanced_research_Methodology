import json
import re
import shutil
from pathlib import Path


APP = Path(__file__).resolve().parents[1]
ROOT = APP.parent
PUBLIC_COURSE = APP / "public" / "course"
MEDIA_SUFFIXES = {
    ".csv", ".jpeg", ".jpg", ".json", ".pdf", ".png", ".py", ".r", ".rds",
    ".svg", ".tsv", ".txt", ".webp", ".xlsx",
}
ADMIN_PAGES = (
    "00_admin/glossary.md",
    "00_admin/research_roadmaps.md",
    "00_admin/software_routes.md",
    "00_admin/syllabus.md",
    "00_admin/tool_map.md",
    "00_admin/writing_style_shared_fa.md",
    "00_admin/style_guide_fa.md",
)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def first_heading(text: str, fallback: str) -> str:
    match = re.search(r"^#\s+(.+?)\s*$", text, re.M)
    if not match:
        return fallback
    title = re.sub(r"<[^>]+>", "", match.group(1)).strip()
    return re.sub(r"^(?:P\d+-)?(?:M|C|R)\d+\s*[—–-]\s*", "", title)


def relative(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def add_markdown(path: Path, pages: dict[str, str]) -> None:
    if path.is_file() and path.suffix.lower() == ".md":
        pages[relative(path)] = read_text(path)


def table_rows(text: str):
    header = None
    for line in text.splitlines():
        if not line.startswith("|"):
            header = None
            continue
        cells = [cell.strip().strip("`") for cell in line.strip().strip("|").split("|")]
        if header is None:
            if any("---" in cell for cell in cells):
                continue
            header = cells
            en = next((i for i, cell in enumerate(header)
                       if "english" in cell.casefold() or "انگلیسی" in cell), None)
            fa = next((i for i, cell in enumerate(header)
                       if "فارسی" in cell or "معادل" in cell), None)
            if en is None or fa is None or en == fa:
                header = None
                continue
            yield from ()
            continue
        if any("---" in cell for cell in cells) or len(cells) < len(header):
            continue
        term, meaning = cells[en], cells[fa]
        if term and meaning and not re.fullmatch(r"[:\- ]+", term):
            yield term, meaning


def explanation_for(english: str, persian: str, pages: dict[str, str],
                   lesson_paths: list[str]) -> tuple[str, str]:
    candidates = []
    terms = [term for term in (english, persian) if term]
    patterns = [re.compile(re.escape(term).replace(r"\ ", r"[\s\u200c-]+"), re.I)
                for term in terms]
    available = [path for path in pages if path.endswith("/lesson.md")]
    paths = lesson_paths or available
    for path in paths:
        text = pages.get(path, "")
        clean = re.sub(r"```[\s\S]*?```|`[^`\n]*`", " ", text)
        clean = re.sub(r"(?m)^\s*#{1,6}\s+.*$|^\s*P\d+-M\d+\s*[—:-].*$", " ", clean)
        clean = re.sub(r"<[^>]+>|\|[^\n]*\|", " ", clean)
        for sentence in re.split(r"(?<=[.!؟؛])\s+", clean):
            sentence = re.sub(r"\s+", " ", sentence).strip(" -*#")
            if not 30 <= len(sentence) <= 360:
                continue
            if not re.search(r"[آابپتثجچحخدذرزژسشصضطظعغفقکگلمنوهی]", sentence):
                continue
            if not any(pattern.search(sentence) for pattern in patterns):
                continue
            score = 2 * bool(re.search(r"یعنی|به معنای|تعریف|نام دارد|می‌نامیم", sentence))
            score += bool(re.search(r"\sاست[.،؛]?$", sentence))
            candidates.append((score, -len(sentence), sentence, path))
    if not candidates and lesson_paths:
        return explanation_for(english, persian, pages, [])
    best = max(candidates, default=(0, 0, "", ""))
    return best[2], best[3]


def glossary_entries(pages: dict[str, str]) -> list[dict]:
    records: dict[str, dict] = {}
    for path, text in pages.items():
        if path != "00_admin/glossary.md" and "## واژه‌نامه" not in text:
            continue
        for english, persian in table_rows(text):
            key = re.sub(r"[\s\u200c-]+", "", english.casefold())
            if not key:
                continue
            row = records.setdefault(key, {
                "en": english,
                "fa": persian,
                "aliases": [],
                "description": "",
                "lessons": [],
            })
            if persian != row["fa"] and persian not in row["aliases"]:
                row["aliases"].append(persian)
            if path != "00_admin/glossary.md" and path.endswith("/lesson.md"):
                row["lessons"].append(path)
    for row in records.values():
        row["lessons"] = list(dict.fromkeys(row["lessons"]))
        row["description"], context_path = explanation_for(
            row["en"], row["fa"], pages, row["lessons"]
        )
        if context_path and context_path not in row["lessons"]:
            row["lessons"].append(context_path)
    return sorted(records.values(), key=lambda row: row["en"].casefold())


def collect_content(manifest: list[dict], tools: list[dict]):
    pages: dict[str, str] = {}
    assets: set[str] = set()
    for page in [ROOT / "README.md", *(ROOT / name for name in ADMIN_PAGES)]:
        add_markdown(page, pages)

    roots = {ROOT / row["path"].split("/")[0] for row in manifest}
    roots.update({ROOT / "online_tools", ROOT / "data"})
    for base in sorted(roots):
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*")):
            if not path.is_file() or any(part.startswith(".") for part in path.relative_to(ROOT).parts):
                continue
            if path.suffix.lower() == ".md":
                add_markdown(path, pages)
            elif path.suffix.lower() in MEDIA_SUFFIXES:
                assets.add(relative(path))

    for base in (ROOT / "outputs" / "phase5", ROOT / "outputs" / "phase6",
                 ROOT / "outputs" / "phase7", ROOT / "outputs" / "phase4"):
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*")):
            if path.is_file() and path.suffix.lower() in MEDIA_SUFFIXES:
                assets.add(relative(path))

    for asset in sorted(assets):
        source = ROOT / asset
        target = PUBLIC_COURSE / asset
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
    return pages, sorted(assets)


def module_code(row: dict, lesson_text: str) -> str:
    folder = row["module"].split("_", 1)[0]
    match = re.match(r"(M|C|R)\d+", folder)
    if match:
        return match.group(0)
    title = first_heading(lesson_text, folder)
    match = re.match(r"(?:P\d+-)?((?:M|C|R)\d+)", title)
    if not match:
        raise ValueError(f"Cannot determine module code for {row['path']}")
    return match.group(1)


def main() -> None:
    manifest_path = ROOT / "00_admin" / "course_manifest.json"
    manifest = json.loads(read_text(manifest_path))
    tools_path = ROOT / "online_tools" / "modules.json"
    tools = json.loads(read_text(tools_path))
    pages, assets = collect_content(manifest, tools)

    phases: dict[str, dict] = {}
    modules: list[dict] = []
    lessons: list[dict] = []
    ordered_paths: list[str] = []

    for row in manifest:
        path = row["path"]
        lesson_path = f"{path}/lesson.md"
        exercise_path = f"{path}/exercises.md" if row["exercises"] else None
        answer_path = f"{path}/solutions.md" if row["solutions"] else None
        if lesson_path not in pages:
            raise FileNotFoundError(f"Missing lesson: {lesson_path}")
        if not exercise_path or exercise_path not in pages:
            raise FileNotFoundError(f"Missing exercises: {path}")
        if not answer_path or answer_path not in pages:
            raise FileNotFoundError(f"Missing solutions: {path}")

        code = module_code(row, pages[lesson_path])
        phase_id = f"phase-{row['phase']}"
        phase_dir = ROOT / path.split("/")[0]
        phase_page = phase_dir / "README.md"
        phase_title = first_heading(read_text(phase_page), f"فاز {row['phase']}")
        phase = phases.setdefault(phase_id, {
            "id": phase_id,
            "title": phase_title,
            "modules": [],
            "order": row["phase"],
        })
        module_id = f"p{row['phase']}-{code.lower()}"
        module_page = f"{path}/README.md"
        module_title = first_heading(pages.get(module_page, ""), code)
        lesson_id = module_id
        lesson_title = first_heading(pages[lesson_path], module_title)
        exercise_id = f"{lesson_id}-ALL"
        module = {
            "id": module_id,
            "code": code,
            "title": module_title,
            "path": module_page if module_page in pages else lesson_path,
            "lessons": [lesson_id],
            "phase": phase_id,
            "phase_title": phase_title,
        }
        modules.append(module)
        phase["modules"].append(module_id)
        lessons.append({
            "id": lesson_id,
            "module": module_id,
            "module_title": module_title,
            "title": lesson_title,
            "path": lesson_path,
            "exercises_path": exercise_path,
            "solutions_path": answer_path,
            "exercises": [{
                "id": exercise_id,
                "title": "تمرین‌های ماژول",
                "question": pages[exercise_path],
                "answer": pages[answer_path],
            }],
        })
        ordered_paths.extend(
            page for page in (module_page, lesson_path, exercise_path, answer_path)
            if page in pages
        )

    for tool in tools:
        path = tool["path"]
        lesson_path = f"{path}/lesson.md"
        exercise_path = f"{path}/exercises.md"
        answer_path = f"{path}/solutions.md"
        for needed in (lesson_path, exercise_path, answer_path):
            if needed not in pages:
                raise FileNotFoundError(f"Missing online-tool page: {needed}")
        phase_id = "online-tools"
        phase = phases.setdefault(phase_id, {
            "id": phase_id,
            "title": "کارگاه‌های ابزارهای برخط",
            "modules": [],
            "order": 9,
        })
        code = tool["id"].split("_", 1)[0].upper()
        module_id = f"online-{code.lower()}"
        module_page = f"{path}/README.md"
        module_title = tool["title"]
        lesson_id = module_id
        exercise_id = f"{lesson_id}-ALL"
        modules.append({
            "id": module_id,
            "code": code,
            "title": module_title,
            "path": module_page if module_page in pages else lesson_path,
            "lessons": [lesson_id],
            "phase": phase_id,
            "phase_title": phase["title"],
        })
        phase["modules"].append(module_id)
        lessons.append({
            "id": lesson_id,
            "module": module_id,
            "module_title": module_title,
            "title": first_heading(pages[lesson_path], module_title),
            "path": lesson_path,
            "exercises_path": exercise_path,
            "solutions_path": answer_path,
            "exercises": [{
                "id": exercise_id,
                "title": "تمرین کارگاه",
                "question": pages[exercise_path],
                "answer": pages[answer_path],
            }],
        })
        ordered_paths.extend(
            page for page in (module_page, lesson_path, exercise_path, answer_path)
            if page in pages
        )

    phase_rows = sorted(phases.values(), key=lambda phase: phase["order"])
    sequence = list(dict.fromkeys(["README.md", *ordered_paths, *pages.keys()]))
    navigation = {}
    for index, path in enumerate(sequence):
        navigation[path] = {
            "previous": sequence[index - 1] if index else "",
            "next": sequence[index + 1] if index + 1 < len(sequence) else "",
            "home": "README.md",
        }

    catalog = {
        "phases": phase_rows,
        "modules": modules,
        "lessons": lessons,
        "pages": pages,
        "navigation": navigation,
        "assets": assets,
        "glossary": glossary_entries(pages),
    }
    generated = APP / "src" / "course.generated.json"
    generated.write_text(
        json.dumps(catalog, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )
    print(
        f"{len(phase_rows)} phases, {len(modules)} modules, {len(lessons)} lessons, "
        f"{sum(len(lesson['exercises']) for lesson in lessons)} exercises, "
        f"{len(catalog['glossary'])} glossary entries, {len(assets)} downloadable files"
    )


if __name__ == "__main__":
    main()
