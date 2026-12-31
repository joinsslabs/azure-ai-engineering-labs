"""Check module structure, internal links and file references. Needs no dependencies."""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LAB_FILES = [
    "README.md",
    "architecture-flow.md",
    "prerequisites.md",
    "implementation-steps.md",
    "validation-checks.md",
    "troubleshooting.md",
    "cleanup.md",
    "proof-of-execution.md",
]
EXPECTED_MODULES = 16
SKIP = {".venv", ".git", "node_modules", "out", ".pytest_cache"}
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
REPO_PATH = re.compile(
    r"(?<![\w/.<>-])((?:src|infra|scripts|data|tests|\.github|\d\d-[a-z-]+)/[\w./-]+"
    r"\.(?:py|sh|bicep|xml|jsonl?|md|yml))"
)


def main() -> int:
    problems: list[str] = []
    modules = sorted(p for p in ROOT.glob("[0-9][0-9]-*") if p.is_dir())
    if [m.name[:2] for m in modules] != [f"{n:02}" for n in range(1, EXPECTED_MODULES + 1)]:
        problems.append(f"Expected modules 01 to {EXPECTED_MODULES}, found {len(modules)}")
    for module in modules:
        for relative in ["README.md", *(f"lab/{name}" for name in LAB_FILES)]:
            if not (module / relative).is_file():
                problems.append(f"{module.name}/{relative} is missing")

    for file in sorted(ROOT.rglob("*.md")):
        if SKIP & set(file.relative_to(ROOT).parts):
            continue
        text = file.read_text(encoding="utf-8")
        name = file.relative_to(ROOT)
        if text.count("```") % 2:
            problems.append(f"{name}: unclosed code block")
        for target in LINK.findall(text):
            if re.match(r"[a-z]+:", target) or target.startswith("#"):
                continue
            if not (file.parent / target.split("#")[0]).exists():
                problems.append(f"{name}: broken link {target}")
        for path in REPO_PATH.findall(text):
            # Files named zz-* are created by the learner during a lab.
            if not (ROOT / path).exists() and not Path(path).name.startswith("zz-"):
                problems.append(f"{name}: mentions {path}, which does not exist")

    print("\n".join(problems) if problems else f"OK: {len(modules)} modules")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
