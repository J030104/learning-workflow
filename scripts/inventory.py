"""List likely study sources in one course. No content reads or writes."""

import argparse
import json
import os
from pathlib import Path
import stat

SKIP = {"node_modules", "dist", "build", "venv", "__pycache__", "site-packages",
        "target", "vendor", "test-results"}
FORMATS = set("md markdown txt org rst tex pdf doc docx ppt pptx odp html htm "
              "ipynb py js ts c cpp h java rs m jl r csv tsv xlsx json yaml yml "
              "srt vtt mp4 mov m4a mp3 wav png jpg jpeg svg webp".split())
HINTS = ("syllabus", "readme", "learning_memory", "progress", "roadmap",
         "teaching_guide", "course.json", "site.json", "index.md", "history",
         "summary", "outline", "進度", "學習", "大綱", "摘要", "紀錄")


def inventory(root, match):
    rows, errors = [], []

    def report(error):
        errors.append(os.path.relpath(error.filename or root, root))

    for folder, dirs, files in os.walk(root, onerror=report, followlinks=False):
        base = Path(folder)
        dirs[:] = [d for d in dirs if not d.startswith(".") and
                   d.casefold() not in SKIP and not (base / d).is_symlink()]
        for name in files:
            path = base / name
            rel = path.relative_to(root).as_posix()
            if name.startswith(".") or path.suffix[1:].casefold() not in FORMATS:
                continue
            if match.casefold() not in rel.casefold():
                continue
            try:
                info = path.lstat()
            except OSError as error:
                report(error)
                continue
            if stat.S_ISREG(info.st_mode):
                priority = any(word in name.casefold() for word in HINTS)
                rows.append((not priority, rel.count("/"), rel, info.st_mtime_ns, info.st_size))
    rows.sort()
    return rows, errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("course", type=Path)
    parser.add_argument("--match", default="")
    parser.add_argument("--offset", type=int, default=0)
    args = parser.parse_args()
    root = args.course.resolve()
    if (not root.is_dir() or root in {Path.home(), root.parent, Path(__file__).resolve().parents[1]}
            or args.course.is_symlink() or args.offset < 0):
        parser.error("Select a single course directory and a nonnegative offset.")
    rows, errors = inventory(root, args.match)
    end = args.offset + 60
    print(json.dumps({
        "candidates": len(rows), "next_offset": end if end < len(rows) else None,
        "scan_errors": len(errors), "error_examples": errors[:5],
        "columns": ["relative_path", "mtime_ns", "bytes"],
        "files": [row[2:] for row in rows[args.offset:end]]
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
