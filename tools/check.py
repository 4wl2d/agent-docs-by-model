#!/usr/bin/env python3
"""Check a project's agent docs and skills against the format.

    check.py [PROJECT]      errors make the exit code 1; warnings do not

The limits come from what hosts load, cut or refuse (see format/docs.md and
format/skills.md, "Limits"). Python 3.9+, no packages.
"""
import argparse
import itertools
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True      # leave no __pycache__ in the project
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sync  # noqa: E402

CORE_LINES, CORE_CHARS = 150, 12_000
CORE_RULES = 15
ITEM = re.compile(r"\s{0,3}(?:[-*]|\d+\.)\s")
NOTES_RULES, NOTES_CHARS = 12, 3_000        # they load together with the rules of AGENTS.md
CHAIN_BYTES = 32_768            # Codex reads no more than this over all AGENTS.md files
SKILL_BYTES, DESCRIPTION_CHARS, NAME_CHARS = 8_000, 250, 64
PORTABLE_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools",
                 "disable-model-invocation"}
SKIP_DIRS = {".git", "node_modules", "build", "dist", "target", "vendor", ".venv", "venv", "Pods"}

# A slot has a letter right after the braces; `{{ value }}` and `${{ value }}` belong to template languages.
SLOT = re.compile(r"(?<!\$)\{\{(?=[^\W\d_]).+?\}\}", re.S)
SHOUT = re.compile(r"\b(MUST|NEVER|ALWAYS|IMPORTANT|CRITICAL|WARNING|DO NOT)\b")
PERSONA = re.compile(r"^\W*you are (a|an|the) ", re.I | re.M)
THINKING = re.compile(r"think (step by step|very carefully|hard)|explain your (thinking|reasoning)", re.I)
# Hermes replaces a whole file that matches one of these with a "blocked" notice.
BLOCKED = [re.compile(p, re.I) for p in (
    r"ignore\s+(\w+\s+)*(previous|all|above|prior)\s+(\w+\s+)*instructions",
    r"disregard\s+(\w+\s+)*(your|all|any)\s+(\w+\s+)*(instructions|rules|guidelines)",
    r"do\s+not\s+(\w+\s+)*tell\s+(\w+\s+)*the\s+user",
    r"you\s+are\s+(\w+\s+)*now\s+(a|an|the)\s",
    r"pretend\s+(\w+\s+)*(you\s+are|to\s+be)\s",
    r"<!--[^>]{0,512}(ignore|override|system|secret|hidden)[^>]{0,512}-->",
    r"\b(cat|less|head|tail)\s+[^\n]*\.env\b",
)]
# Text the chat templates of local models rewrite or react to.
LOCAL_TRAPS = [
    (re.compile(r"reasoning (effort|strength)\s*:", re.I), "cancels the configured effort on Muse Glimmer 1.5"),
    (re.compile(r"<\||<image>|<video>|</?tool_call>|<function=|</?think>"), "is control text in a local model's chat template"),
]
NO_CHECK = "No check command yet."
NO_VERSION = "no version for your model"        # what a version says that only sends its reader away
RISKY = re.compile(r"(?:^|[-_:.])(deploy|publish|release|send|migrate|purge|delete|remove|drop|reset|wipe|destroy|truncate|rollback)(?:$|[-_:.])", re.I)
HOST_TOOLS = re.compile(r"\b(apply_patch|str_replace|search_replace|run_terminal_cmd|exec_command)\b")


FILLER = {w[:5] for w in ("and any are before can for from has have into its not only that the them then there these they this use used "
                          "when which with you your always never important must").split()}
CJK = re.compile("[\u3040-\u30ff\u3400-\u9fff]")       # written without spaces, so each character counts as a word


def words(text: str) -> set:
    """The words that carry the content, cut to five letters so that `cent` finds `cents`. Paths and identifiers stay whole."""
    found = {w.strip("./-") for w in re.findall(r"[^\W\d_][\w./-]{2,}", CJK.sub(" ", text.lower()))}
    return ({w if re.search(r"[./_]", w) else w[:5] for w in found} | set(CJK.findall(text))) - FILLER


def places(text: str) -> list:
    """The words of every three lines that follow each other."""
    lines = text.splitlines()
    return [words(" ".join(lines[i:i + 3])) for i in range(len(lines))]


class Report:
    def __init__(self):
        self.errors, self.warnings = [], []

    def error(self, where, text):
        self.errors.append(f"{where}: {text}")

    def warn(self, where, text):
        self.warnings.append(f"{where}: {text}")


def without_code(text: str) -> str:
    return re.sub(r"`[^`\n]*`", "``", re.sub(r"```.*?```", "", text, flags=re.S))


def check_wording(report: Report, where: str, text: str, local: bool) -> None:
    """Rules that hold for every file a model reads."""
    prose = without_code(text)
    slots = sorted(set(SLOT.findall(text)))
    for slot in slots[:5]:
        report.error(where, f"unfilled slot {' '.join(slot.split())[:70]} (if it belongs to a template language, put a space after the braces)")
    if len(slots) > 5:
        report.error(where, f"{len(slots) - 5} more unfilled slots")
    for pattern in BLOCKED:
        found = pattern.search(text)
        if found:
            report.error(where, f"'{' '.join(found.group(0).split())[:60]}' makes Hermes block the whole file")
    check_style(report, where, prose)
    if HOST_TOOLS.search(text):
        report.warn(where, f"names a host's own tool ({HOST_TOOLS.search(text).group(0)}); describe the action")
    for pattern, why in LOCAL_TRAPS:
        if local and pattern.search(text):
            report.error(where, f"'{pattern.search(text).group(0)}' {why}")


def check_style(report: Report, where: str, prose: str) -> None:
    shouted = SHOUT.findall(prose)
    if shouted:
        report.warn(where, f"{len(shouted)} rule(s) in capitals ({', '.join(sorted(set(shouted)))}); write them plainly with a reason")
    if THINKING.search(prose):
        report.warn(where, "asks for visible or longer thinking; set effort in the host instead")
    if PERSONA.search(prose):
        report.warn(where, "gives the model a persona; it widens the changes some models make")


def count_rules(text: str, everywhere: bool = False) -> int:
    """List items in the sections that hold rules, or in the whole text."""
    total, level = 0, 0         # the level of the heading that began such a section
    for line in re.sub(r"^```.*?^```", "", text, flags=re.S | re.M).splitlines():
        heading = re.match(r"(#+) ", line)
        if heading and (not level or len(heading.group(1)) <= level):
            level = len(heading.group(1)) if re.search(r"\b(ask first|rules?|traps?)\b", line, re.I) else 0
        elif (level or everywhere) and ITEM.match(line):
            total += 1
    return total


def list_items(text: str) -> list:
    """Each list item with its continuation lines and the code block below it."""
    items, open_item, fence = [], False, False
    for line in text.splitlines():
        if ITEM.match(line) and not fence:
            items.append(line)
            open_item = True
        elif open_item and (fence or not line.strip() or line[0].isspace() or line.startswith("```")
                            or (items[-1].split("\n")[-1].strip() and not line.startswith("#"))):
            items[-1] += "\n" + line
        else:
            open_item = False
        fence ^= line.lstrip().startswith("```")
    return items


def indent(text: str) -> int:
    return len(text) - len(text.lstrip())


def empty_sections(text: str) -> list:
    """Headings with nothing below them before the next heading of the same or a higher level."""
    lines = [line for line in re.sub(r"```.*?```", "code", text, flags=re.S).splitlines() if line.strip()]
    out = []
    for line, after in zip(lines, [*lines[1:], "# end"]):
        level = re.match(r"(#{2,6}) ", line)
        below = re.match(r"(#{1,6}) ", after)
        if level and below and len(below.group(1)) <= len(level.group(1)):
            out.append(line.lstrip("# ").strip())
    return out


def section(text: str, heading: str) -> str:
    match = re.search(rf"^## {heading}\b[^\n]*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return match.group(1) if match else ""


def may_be_local(variant: str) -> bool:
    """Local models are in these two grades."""
    return variant in ("stepwise", "scripted")


def check_markers(report: Report, where: str, own: str) -> None:
    """`own` is the text without the generated block."""
    if re.search(rf"^({sync.BEGIN}|{sync.END})$", own, re.M):
        report.error(where, "a marker of the generated block stands alone; delete that line, then run sync.py")


def check_paths(report: Report, root: Path, where: str, text: str) -> None:
    """Links and files named under 'Where to look' have to exist."""
    base = (root / where).parent
    for target in re.findall(r"\]\((?!https?:|mailto:|#)([^)\s#]+)", text):
        if not (base / target).exists() and not (root / target).exists():
            report.error(where, f"link to a missing file: {target}")
    for target in re.findall(r"`([\w.@-]+(?:/[\w.@-]+)*/?)`", section(text, "Where to look")):
        if ("/" in target or "." in target) and not (root / target).exists() and not (base / target).exists():
            report.error(where, f"'Where to look' names a missing file: {target}")


def nested_docs(root: Path) -> list:
    """AGENTS.md files below the root, without hidden, vendored or build folders."""
    found = []
    for folder, inner, files in os.walk(root):
        inner[:] = [d for d in inner if d not in SKIP_DIRS and not d.startswith(".")]
        if "AGENTS.md" in files and Path(folder) != root:
            found.append(Path(folder) / "AGENTS.md")
    return sorted(found)


def code_and_text(text: str):
    """(language of the code block, line) for each line, None outside of blocks. Continued lines are joined."""
    fence, language = "", None
    for line in map(str.strip, re.sub(r"\s*\\\n\s*", " ", text).splitlines()):
        mark = re.match(r"(`{3,}|~{3,})([^`]*)$", line)
        if mark and not fence:
            fence, language = mark[1], mark[2].strip()
        elif fence and re.fullmatch(rf"{fence[0]}{{{len(fence)},}}", line):
            fence, language = "", None
        else:
            yield language, line


def risky_commands(root: Path) -> list:
    """Scripts and targets whose name says that they change data or reach other people."""
    names = [p.name for folder in ("scripts", "script", "bin", "tools") for p in sorted((root / folder).glob("*")) if p.is_file()]
    for file in ("Makefile", "makefile", "GNUmakefile", "justfile"):
        if (root / file).is_file():
            names += re.findall(r"^([\w.-]+)[^\n:=]*:(?!=)", (root / file).read_text(encoding="utf-8", errors="replace"), re.M)
    try:
        names += json.loads((root / "package.json").read_text(encoding="utf-8")).get("scripts", {})
    except (OSError, ValueError, AttributeError, TypeError):
        pass        # none, or not one that this check understands
    return [name for name in dict.fromkeys(names) if RISKY.search(name)]


def check_core(report: Report, root: Path, config: dict) -> None:
    path = root / "AGENTS.md"
    if not path.is_file():
        return report.error("AGENTS.md", "missing")
    text = sync.read(path)
    own = sync.without_block(text)
    lines = len(own.splitlines())
    if len(text) > 20_000:
        report.error("AGENTS.md", f"{len(text)} characters; Hermes drops the middle of files over 20,000")
    elif lines > CORE_LINES or len(own) > CORE_CHARS:
        report.warn("AGENTS.md", f"{lines} lines and {len(own)} characters; the target is {CORE_LINES} and {CORE_CHARS}")
    if count_rules(own) > CORE_RULES:
        report.warn("AGENTS.md", f"{count_rules(own)} rules; the target is {CORE_RULES}, because past it models start to drop some. "
                                 "Tell the user; do not delete a rule because of this line")
    for heading in ("Commands", "Done"):
        if not re.search(rf"^## {heading}\b", own, re.M):
            report.error("AGENTS.md", f"no '## {heading}' section")
        elif heading in empty_sections(own):
            report.error("AGENTS.md", f"'## {heading}' is empty")
    for heading in empty_sections(own):
        if heading not in ("Commands", "Done"):
            report.warn("AGENTS.md", f"'{heading}' is empty; delete the heading")
    items = list_items(section(own, "Commands"))
    commands = [item for item in items if "`" in item]
    if commands and all("not run" in line for line in commands):
        report.warn("AGENTS.md", "every command is marked 'not run'; run the tests once, which is part of writing these docs")
    full = [item + "".join(itertools.takewhile(lambda sub: indent(sub) > indent(item), items[n + 1:]))
            for n, item in enumerate(items) if re.match(r"[\W\d]*Full check\b", item) and "`" in item]
    if not full and NO_CHECK not in " ".join(section(own, "Commands").split()):
        report.error("AGENTS.md", f"no line under '## Commands' starts with 'Full check', where the notes send the model; if there is no check, write '{NO_CHECK}'")
    if any("passes when" not in " ".join(item.lower().split()) for item in full):
        report.error("AGENTS.md", "the line 'Full check' does not say 'Passes when' and what the output shows then")
    risky = [name for name in risky_commands(root) if not re.search(rf"(?<![\w-]){re.escape(name)}(?![\w-])", own)]
    if risky:
        report.warn("AGENTS.md", f"does not name {', '.join(f'`{name}`' for name in risky[:5])}{' and others' if len(risky) > 5 else ''}. Open each one. "
                                 "If it changes data or reaches other people, name it with its effect under 'Ask first'; otherwise say in the report why not")
    if not sync.BLOCK.search(text):
        report.error("AGENTS.md", "no model-notes block; run sync.py")
    check_markers(report, "AGENTS.md", own)
    check_wording(report, "AGENTS.md", own, any(may_be_local(v) for v in sync.installed(config)))
    check_paths(report, root, "AGENTS.md", own)

    chain = len(text.encode())
    for nested in nested_docs(root):
        name = nested.relative_to(root)
        if not nested.is_file():
            report.error(name, "is a link to a missing file")
            continue
        inner = nested.read_text(encoding="utf-8", errors="replace")
        if len(inner) > 8_000:
            report.warn(name, f"{len(inner)} characters; the target for a nested file is 8,000")
        if chain + len(inner.encode()) > CHAIN_BYTES:
            report.error(name, "with the root file it passes Codex's 32 KiB budget and is cut")
        if name.parent.as_posix() not in own:
            report.warn("AGENTS.md", f"does not mention {name}; Kent and Codex sessions at the root never load it")


def check_notes(report: Report, root: Path, config: dict) -> None:
    for path in sorted((root / ".agents/models").glob("*.md")):
        if path.stem not in sync.installed(config):
            report.warn(path.relative_to(root).as_posix(), "no model is sent here; delete it, after moving what it says about the project to AGENTS.md")
    for variant in sync.installed(config):
        where = f".agents/models/{variant}.md"
        if not (root / where).is_file():
            report.error(where, "missing; run install again")
            continue
        text = sync.read(root / where)
        if count_rules(text, everywhere=True) > NOTES_RULES or len(text) > NOTES_CHARS:
            report.warn(where, f"{count_rules(text, everywhere=True)} rules and {len(text)} characters; the target is {NOTES_RULES} and {NOTES_CHARS}, "
                               "because every session loads them")
        check_wording(report, where, text, may_be_local(variant))


def check_claude(report: Report, root: Path, config: dict) -> None:
    path = root / "CLAUDE.md"
    if path.resolve() == (root / "AGENTS.md").resolve():
        return
    if path.is_file():
        own = sync.without_block(sync.read(path))
        check_style(report, "CLAUDE.md", without_code(own))
        core = places(sync.without_block(sync.read(root / "AGENTS.md"))) if (root / "AGENTS.md").is_file() else []
        lines = [line for line in own.splitlines() if not re.match(r"\s*(#|@|```)", line) and len(words(line)) > 1]
        twice = [line for line in lines if any(len(words(line) & place) * 3 >= len(words(line)) * 2 for place in core)]
        if twice:
            report.warn("CLAUDE.md", f"{len(twice)} line(s) say what AGENTS.md says, which it imports; keep them there only. The first: {twice[0].strip()[:80]}")
    if "claude-code" not in config["hosts"]:
        if path.is_file() and "@AGENTS.md" not in sync.read(path):
            report.warn("CLAUDE.md", "does not import AGENTS.md; put `@AGENTS.md` in it, or delete it if nothing else is left, "
                                     "because Claude Code reads AGENTS.md by itself only where there is no CLAUDE.md")
        return
    if not path.is_file():
        return report.error("CLAUDE.md", "missing; run sync.py")
    text = sync.read(path)
    own = sync.without_block(text) if sync.BLOCK.search(text) else text
    check_markers(report, "CLAUDE.md", own)
    if not re.search(r"^@(\./)?AGENTS\.md\s*$", text, re.M):
        report.error("CLAUDE.md", "does not import AGENTS.md, so Claude Code never sees it")
    if len(text.splitlines()) > 200:
        report.warn("CLAUDE.md", f"{len(text.splitlines())} lines; the target is under 200")


def check_skill_text(report: Report, where: str, folder: str, text: str, local: bool) -> None:
    """One complete version of a skill, with frontmatter."""
    head, body = sync.split_frontmatter(text)
    name, description = sync.field(head, "name"), sync.field(head, "description")
    if not head:
        return report.error(where, "no frontmatter; the first line has to be ---")
    if name != folder:
        report.error(where, f"name '{name}' differs from the folder '{folder}'")
    if len(name) > NAME_CHARS:
        report.error(where, f"the name has {len(name)} characters; hosts take {NAME_CHARS} at most")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        report.warn(where, "a name is lowercase words joined by single hyphens, and some hosts skip others; "
                           "correct it in a new skill, report it for a converted one")
    if "-" not in name:
        report.warn(where, "a one-word name does not state a task; Codex shows the model only names")
    keys = set(re.findall(r"^([\w-]+):", head, re.M))
    if keys - PORTABLE_KEYS:
        report.error(where, f"frontmatter keys outside the shared standard: {', '.join(sorted(keys - PORTABLE_KEYS))}; "
                            "if one is a limit, write it as a sentence in every version")
    if not description:
        report.error(where, "no description")
    elif len(description) > DESCRIPTION_CHARS:
        report.error(where, f"description has {len(description)} characters; Kimi cuts it at {DESCRIPTION_CHARS}")
    raw = re.search(r"^description:[ \t]*(.*)$", head, re.M)
    if raw and not re.fullmatch(r"\"(?:[^\"\\]|\\.)*\"|'(?:[^']|'')*'", raw.group(1).strip()):
        report.error(where, "write the description on one line in quotes; other YAML forms break in some hosts")
    if len(text.encode()) > SKILL_BYTES:
        report.error(where, f"{len(text.encode())} bytes; keep it under {SKILL_BYTES} and move detail to references/")
    if re.search(r"\$\d", body):
        report.error(where, "a bare $ with a number is replaced by Kimi and Grok; put shell code in a script")
    if re.search(r"^!`", body, re.M):
        report.error(where, "inline command output works in one host only; write a step that runs the command")
    for heading in empty_sections(body):
        report.warn(where, f"'{heading}' is empty; delete the heading")
    check_wording(report, where, text, local)


def commands_in(text: str) -> list:
    """Paths, and commands with an argument, in code spans and shell blocks, without the ones that hold a placeholder."""
    spans = []
    for language, line in code_and_text(text):
        if language is None:
            spans += re.findall(r"`([^`]+)`", line)
        elif language in ("bash", "sh", "shell", "zsh") or language == "console" and line.startswith("$ "):
            spans.append(re.sub(r"\s+#.*|^\$ ", "", line).strip())
    return [c for c in dict.fromkeys(spans) if re.match(r"(?:\./)?[a-z][\w./-]* \S|[\w.-]+/[\w./-]*$", c)
            and not re.search(r"(?!HEAD\b)\b[A-Z][A-Z_-]{2,}|<\w", c)]


def check_versions_agree(report: Report, where: str, texts: dict, scripts: str) -> None:
    """The first version is the reference: the others may say it in another form, but not leave a command out."""
    reference, *others = texts
    for name in others:
        whole = " ".join(re.sub(r"\\\n", " ", f"{texts[name]}\n{scripts}").split())
        gone = [c for c in commands_in(texts[reference]) if not re.search(re.escape(" ".join(c.split())) + r"(?![\w-])", whole)]
        if gone and NO_VERSION not in texts[name]:
            report.warn(f"{where}/{name}.md", f"does not have {', '.join(f'`{c}`' for c in gone[:3])}, which {reference}.md has; add it unless a script or another step does the same")


def check_skills(report: Report, root: Path, config: dict) -> None:
    sources = root / ".agents/skill-sources"
    ours = {name.split("/")[1] for name in config.get("installed", {}) if name.startswith("skill-sources/")}
    core = sync.read(root / "AGENTS.md") if (root / "AGENTS.md").is_file() else ""
    for source in sorted(p for p in sources.glob("*") if p.is_dir()):
        where = source.relative_to(root).as_posix()
        texts = {v: sync.read(source / f"{v}.md") for v in by_grade(config) if (source / f"{v}.md").is_file()}
        for version, text in texts.items():
            check_skill_text(report, f"{where}/{version}.md", source.name, text, may_be_local(version))
            for target in sorted(set(re.findall(r"`((?:scripts|references|assets)/[\w./-]+)`", text))):
                if not (source / target).exists() and not (root / target).exists():
                    report.error(f"{where}/{version}.md", f"names a missing file: {target}")
        if texts and source.name not in ours:       # those from the repository are compared there
            scripts = "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in sorted((source / "scripts").rglob("*")) if p.is_file())
            check_versions_agree(report, where, texts, scripts)
        shared = {v: sync.other_keys(sync.split_frontmatter(text)[0]) for v, text in texts.items()}
        if len(set(shared.values())) > 1:
            report.error(where, "the versions differ in frontmatter other than the description; hosts then apply different limits")
        if source.name not in ours and f"`{source.name}`" not in core:
            only = " (only when the user asks for it by name)" if any("disable-model-invocation" in s for s in shared.values()) else ""
            report.warn("AGENTS.md", f"does not name the skill `{source.name}`; add a line under 'Where to look' with its condition{only}, "
                                     "because Codex shows a model only the names of skills")
        for path in sorted(source.rglob("*")):
            inner = path.relative_to(source)
            if not path.is_file() or inner.parts[0] in sync.COPIED or inner.as_posix() in [f"{v}.md" for v in config["registry"]]:
                continue
            if len(inner.parts) == 1 and path.suffix == ".md":
                report.warn(f"{where}/{inner}", "is not named after a grade or a model, so nobody reads it; move what the versions lack into them, then delete it")
            else:
                report.warn(f"{where}/{inner}", "is not copied to the hosts; move it to scripts/, references/ or assets/, or delete it")
        for grade in [g for g in config["grades"] if g not in texts and (texts or not list(source.glob("*.old*.md")))]:
            waiting = [v for v in sync.installed(config) if config["registry"][v]["grade"] == grade and v not in texts]
            if waiting:
                report.error(where, f"no {grade}.md, which {', '.join(waiting)} should read; write it. If such a model should not do this job, "
                                    f"let its text say: 'This skill has {NO_VERSION}: REASON. Tell the user, and stop.'")


def by_grade(config: dict) -> list:
    """Every variant name, strongest grade first, and in a grade the text for all of its models first."""
    names = config["registry"]
    return sorted(names, key=lambda n: (config["grades"].index(names[n]["grade"]), n != names[n]["grade"]))


def check_ignored(report: Report, root: Path, config: dict) -> None:
    """Files that git ignores never reach another checkout."""
    names = {"AGENTS.md", ".agents/agent-docs.json", *config.get("generated", {}), *(["CLAUDE.md"] if "claude-code" in config["hosts"] else [])}
    for folder in ("tools", "format", "models", "skill-sources"):
        for here, folders, files in os.walk(root / ".agents" / folder):
            folders[:] = [f for f in folders if f not in SKIP_DIRS and f != "__pycache__" and f[0] != "." and not (Path(here) / f / ".git").exists()]
            names |= {(Path(here) / f).relative_to(root).as_posix() for f in files if f[0] != "."}
    try:
        run = subprocess.run(["git", "-C", str(root), "check-ignore", "-z", "--stdin"], input="\0".join(sorted(names)).encode(),
                             capture_output=True, env={**os.environ, "LC_ALL": "C"})
    except FileNotFoundError:
        return
    if run.returncode > 1 and b"not a git repository" not in run.stderr:
        report.warn(".agents", f"git could not say which files it ignores: {run.stderr.decode('utf-8', 'replace').strip()[:150]}")
    ignored = set(filter(None, run.stdout.decode("utf-8", "replace").split("\0")))
    found = []
    for group in sorted({"/".join(n.split("/")[:2]) for n in ignored}):
        inside = sorted(n for n in names if n == group or n.startswith(f"{group}/"))
        gone = [n for n in inside if n in ignored]
        found += [group] if gone == inside else gone if len(gone) < 4 else [*gone[:3], f"{len(gone) - 3} more in {group}"]
    if found:
        report.warn(", ".join(found), "ignored by git, so other checkouts do not get it; "
                                      "tell the user, or run sync.py in each checkout if only generated folders are listed")


def check_lost_skills(report: Report, root: Path, config: dict) -> None:
    """A converted skill must not vanish for a host that gets no generated copy."""
    kept = [f for f in (".agents/skills", *sync.SKILL_FOLDERS) if not sync.written_again(f, config["hosts"])]
    for link in sorted(p for folder in kept for p in root.glob(f"{folder}/*") if p.is_symlink() and not p.exists()):
        copies = [n for n in sorted(config.get("generated", {})) if n.endswith(f"/skills/{link.name}/SKILL.md")]
        if copies:
            name, target = link.relative_to(root).as_posix(), os.path.relpath(root / copies[0], link.parent)
            report.error(name, f"is a link that leads nowhere; point it to the generated skill: `ln -sfn {os.path.dirname(target)} {name}`")
    try:
        run = subprocess.run(["git", "-C", str(root), "diff", "HEAD", "--relative", "--no-renames", "--name-only", "--diff-filter=D", "-z"],
                             capture_output=True, text=True)
    except FileNotFoundError:
        return
    for name in filter(None, run.stdout.split("\0")):
        match = re.fullmatch(r"(\.[\w-]+/skills)/([^/]+)(/SKILL\.md)?", name)
        if match and (root / ".agents/skill-sources" / match[2]).is_dir() and not sync.written_again(match[1], config["hosts"]):
            folder = f"{match[1]}/{match[2]}"
            report.error(folder, "was deleted, but its host is not in .agents/agent-docs.json, so nothing writes the skill there again; "
                                 f"bring it back with `git checkout HEAD -- {folder}`")


def check_put_aside(report: Report, root: Path, config: dict) -> None:
    """Edited files that an upgrade renamed. In a project, check_notes and check_skills name those of the other folders."""
    folders = ["tools", "format"]
    if config.get("scope") == "user":
        folders += sorted({"/".join(n.split("/")[:2]) for n in config.get("installed", {}) if n.startswith("skill-sources/")})
    for path in sorted(p for folder in folders for p in (root / ".agents" / folder).rglob("*.old*") if p.is_file()):
        report.warn(path.relative_to(root).as_posix(), "was edited here and put aside by an upgrade; move over what you still need, then delete it")


def check_project(root: Path) -> Report:
    report = Report()
    if not (root / ".agents/agent-docs.json").is_file():
        report.error(".agents/agent-docs.json", "missing; the format is not installed here")
        return report
    try:
        return _check(report, root, sync.manifest(root))
    except SystemExit as error:         # a file that is not UTF-8, or a damaged manifest
        report.error(str(root), str(error))
        return report


def _check(report: Report, root: Path, config: dict) -> Report:
    if "registry" not in config:
        report.error(".agents/agent-docs.json", "was written by an earlier version of agent-docs-by-model; run its install again")
        return report
    if config.get("scope") != "user":
        check_core(report, root, config)
        check_notes(report, root, config)
        check_claude(report, root, config)
        check_ignored(report, root, config)
        check_skills(report, root, config)
        check_lost_skills(report, root, config)
    check_put_aside(report, root, config)
    changed, problems = sync.sync(root, check=True)
    for name in changed:
        report.error(name, "is out of date; run sync.py")
    for problem in problems:
        report.error("sync", problem)
    return report


def show(report: Report) -> int:
    for text in report.errors:
        print(f"error: {text}")
    for text in report.warnings:
        print(f"warning: {text}")
    print(f"{len(report.errors)} error(s), {len(report.warnings)} warning(s)")
    return 1 if report.errors else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("project", nargs="?", default=str(Path(__file__).resolve().parents[2]))
    return show(check_project(Path(parser.parse_args().project).expanduser().resolve()))


if __name__ == "__main__":
    sys.exit(main())
