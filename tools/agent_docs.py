#!/usr/bin/env python3
"""Install agent docs and skills in the form that each grade of model needs.

    agent_docs.py which                          this session's model: its variant, skill files and working notes
    agent_docs.py scan    [scope]                models used recently, by host and project
    agent_docs.py plan    [scope]                variants and files for each project; writes nothing
    agent_docs.py install --project PATH         write the format into a project
    agent_docs.py install --user                 put the rollout skills into your own skill folders
    agent_docs.py check   --project PATH         check an installed project
    agent_docs.py uninstall --project PATH       remove what install wrote and nobody changed

scope: --project PATH (repeatable; default: the current folder) or --all
       --days N (default 30; give install the same N as plan), --full reads every
       transcript line, --json prints data
install: --variant HOST=VARIANT (repeatable) replaces the choice made from usage for that host
         --place MODEL=VARIANT (repeatable) places one model by hand; the project remembers it

Python 3.9+ and git, no packages. Reads session metadata only: model, folder, time.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check  # noqa: E402
import install  # noqa: E402
import notes  # noqa: E402
import registry  # noqa: E402
import scan  # noqa: E402
import sync  # noqa: E402


# What a host asks of its user before it loads a project's files.
HOST_NEEDS = {"grok": "Grok loads project docs and skills only in a folder that you trust (it asks, or start it with --trust)",
              "hermes": "Hermes loads project skills only after `hermes skills trust`"}


def usage(args) -> dict:
    """The scan report. A folder named by the user keeps its own path: the
    threads of a worktree are counted with its repository, but files go where
    the user pointed."""
    if args.all:
        return scan.scan(days=args.days, hosts=args.host, full=args.full)
    named = [str(Path(p).expanduser().resolve()) for p in args.project or ["."]]
    report = scan.scan(days=args.days, hosts=args.host, full=args.full, only=named)
    found = {p["path"]: p for p in report["projects"]}
    projects = scan.Projects()
    report["projects"] = list({top: {**found[projects.resolve(name)[0]], "path": top}
                               for name in named for top in [scan.toplevel(name)]}.values())
    return report


def widened(args) -> list:
    """Named folders that are only a part of the checkout that the files go to."""
    pairs = [(name, scan.toplevel(str(Path(name).expanduser().resolve()))) for name in args.project or []]
    return [f"{name} is only a folder inside the repository {top}, and the docs are for all of it; ask the user first if they meant the folder alone"
            for name, top in pairs if Path(top).is_dir() and not Path(name).expanduser().samefile(top)]


def missing(args) -> list:
    """Named folders that do not exist."""
    return [name for name in args.project or [] if not Path(name).expanduser().is_dir()]


def cmd_which(args) -> int:
    host, model = ("", args.model) if args.model else notes.running_model()
    if not model:
        print("The running model could not be identified. If your model id is in your system prompt, "
              "run: agent_docs.py which --model ID")
        print("Otherwise add `--model unknown`, or `--model 7b` for a model that runs on this machine.")
        return 1
    found = registry.resolve(model)
    print(f"model: {model}\nhost: {host or 'not looked up'}\nvariant: {found['variant']}\ngrade: {found['grade']}")
    if host == "claude-code":
        print("(a subagent sees the id of its main session; if your system prompt names another id, add --model ID)")
    if found["why"]:
        print(f"why: {found['why']}")
    if found["fit"] == "name":
        print("placed by its name only; docs/grades.md says how to place it by what it does")
    print("skills written for you:")
    for folder in sorted(p for p in (registry.REPO / "skills").iterdir() if p.is_dir()):
        own = folder / f"{found['variant']}.md"
        print(f"  {own if own.is_file() else folder / (found['grade'] + '.md')}")
    print(f"\nHow you work best, here and in every project:\n\n{install.notes_for(found['variant']).strip()}")
    return 0


def cmd_scan(args) -> int:
    report = usage(args)
    if args.json:
        print(json.dumps(report, indent=2))
        return 0
    print(f"Since {report['since']} ({report['days']} days)")
    for host, entry in report["hosts"].items():
        print(f"  {host}: {entry['status']}{', ' + str(entry['sessions']) + ' sessions' if 'sessions' in entry else ''}"
              f"{' (' + entry['note'] + ')' if entry['note'] else ''}")
    if args.all:
        print("Models")
        for row in report["models"]:
            print(f"  {_row(row)} [{', '.join(row['hosts'])}]")
    for project in report["projects"]:
        if args.all and project["kind"] not in ("repo", "folder"):
            continue
        print(f"{project['path']} ({project['kind']})")
        for row in project["models"]:
            print(f"  {row['host']}: {_row(row)}")
        if not project["models"]:
            print("  no sessions found")
    if args.all:
        hidden = [p for p in report["projects"] if p["kind"] not in ("repo", "folder")]
        if hidden:
            print(f"Not projects: {len(hidden)} folders ({', '.join(sorted({p['kind'] for p in hidden}))}); --json lists them")
    return 0


def _row(row) -> str:
    return (f"{row['model']} -> {registry.resolve(row['model'])['variant']}: {row['sessions']} sessions, "
            f"{row['subagent_sessions']} subagents, last {row['last_used']}")


def old_skills() -> None:
    """The skill that sent the agent here may itself be of an earlier version."""
    try:
        old = install.outdated(Path.home())
    except SystemExit as damaged:
        print(f"warning: {damaged}")
        return
    if old:
        print(f"warning: the rollout skills in your home folder are of an earlier version of the format. Follow {registry.REPO / 'AGENTS.md'} "
              "instead, and run `install --user` to renew them")


def cmd_plan(args) -> int:
    for name in missing(args):
        print(f"{name}: this folder does not exist")
    if missing(args):
        return 1
    report = usage(args)
    kinds = ("repo",) if args.all else ("repo", "folder", "unused", "temporary")    # a named folder is a project
    plans = [install.plan(p) for p in report["projects"] if p["kind"] in kinds]
    other = sorted(p["path"] for p in report["projects"] if args.all and p["kind"] == "folder")
    refused = [p for p in report["projects"] if not args.all and p["kind"] not in kinds]
    temporary = sum(1 for p in report["projects"] if args.all and p["kind"] == "temporary")
    usual = install.main_models(report["models"])
    if args.json:
        print(json.dumps({"projects": plans, "folders_not_planned": other,
                          "hosts": report["hosts"], "machine_models": report["models"]}, indent=2))
        return 0
    old_skills()
    for host, entry in report["hosts"].items():
        if entry["status"] == "error":
            print(f"warning: {host} could not be read: {entry['note']}" + (
                f"; if a project is worked on there, add --variant {host}=VARIANT to install (which --model ID prints the variant)" if host in sync.HOSTS else ""))
    for text in widened(args):
        print(f"warning: {text}")
    for one in plans:
        print(f"{one['path']}{' (already installed)' if one['installed'] else ''}")
        if one["damaged"]:
            print(f"  {one['damaged']}")
        elif install.outdated(Path(one["path"])):
            print("  set up by an earlier version of the format; install renames what it wrote and says what is left to do")
        for host, variants in one["hosts"].items():
            print(f"  {host}: {', '.join(variants)}")
        if one["used"]:
            print(f"  models used: {', '.join(one['used'])}")
        elif one["hosts"]:
            print("  this is the earlier choice, without new sessions in this period; install without --variant refreshes it")
        if not one["hosts"]:
            print("  no sessions here in this period; " + (
                "the three models used most on this machine: install "
                + " ".join(f"--variant {h}={v}" for h, variants in usual.items() for v in variants) if usual else
                "choose with install --variant HOST=VARIANT; which --model ID prints the variant of a model"))
        for text in one["skipped"]:
            print(f"  skipped as rare: {text}")
        for model in one["unchecked"]:
            variant = one["models"][model]["variant"]
            print(f"  placed by name only: {model} -> {variant}" +
                  (f"; if it runs on the user's own hardware, add --place {model}=scripted to install" if variant == "stepwise" else ""))
        print(f"  AGENTS.md {one['files']['AGENTS.md']}, CLAUDE.md {one['files']['CLAUDE.md']}, "
              f"{len(one['own_skills'])} skill(s) of its own{': ' + ', '.join(one['own_skills']) if one['own_skills'] else ''}")
    for one in refused:
        print(f"{one['path']}: {one['kind']}, not a project")
    if other:
        print(f"Left out, because they are not git repositories ({len(other)}); name one with --project to include it:")
        for path in other:
            print(f"  {path}")
    if temporary:
        print(f"Left out: {temporary} temporary folder(s); name one with --project to include it")
    if args.all and not plans:
        print(f"No git repository was used in the last {args.days} days; scan --all shows what was found")
    return 0


def _placed(args) -> dict:
    """The models of --place: id -> variant."""
    placed = {}
    for text in args.place or []:
        model, _, variant = text.rpartition("=")
        if not model or not registry.current(variant):
            sys.exit(f"--place {text}: use MODEL=VARIANT\nvariants: {', '.join(registry.VARIANTS)}")
        placed[notes.normalise(model)] = registry.current(variant)
    return placed


def _hosts(args, project: dict) -> dict:
    """The variants for each host: those of --variant where it names the host, else those of the models used."""
    named = {}
    for text in args.variant or []:
        host, _, variant = text.partition("=")
        if host not in sync.HOSTS or not registry.current(variant):
            sys.exit(f"--variant {text}: use HOST=VARIANT\nhosts: {', '.join(sync.HOSTS)}\nvariants: {', '.join(registry.VARIANTS)}")
        named[host] = list(dict.fromkeys([*named.get(host, []), registry.current(variant)]))
    return {**install.plan(project, _placed(args))["hosts"], **named}


def cmd_install(args) -> int:
    if args.all:
        sys.exit("install works on named projects; run plan --all, then install --project for each one")
    for name in missing(args):
        sys.exit(f"{name}: this folder does not exist; nothing was installed")
    if args.user:
        report = scan.scan(days=args.days, hosts=args.host, full=args.full)
        rows = [{"host": h, **{k: m[k] for k in ("model", "sessions", "subagent_sessions", "last_used")}}
                for m in report["models"] for h in m["hosts"]]
        targets = [(Path.home(), _hosts(args, {"path": str(Path.home()), "kind": "home", "models": rows}))]
    else:
        report = usage(args)
        targets = [(Path(p["path"]), _hosts(args, p)) for p in report["projects"]]
        used = {Path(p["path"]): install.plan(p)["used"] for p in report["projects"]}
        for project in report["projects"]:
            path = Path(project["path"])
            if project["kind"] == "home" or scan.git_folder(path):
                sys.exit(f"{path}: {'the home folder' if project['kind'] == 'home' else 'a git folder without a checkout'}, "
                         "not a project; nothing was installed")
            try:
                install.check_target(path)      # all of them before the first write
            except SystemExit as error:
                sys.exit(f"{error}; nothing was installed")
    for text in widened(args):
        print(f"warning: {text}")
    if not args.user:
        old_skills()
    failed = False
    for root, hosts in targets:
        hosts = hosts or install.installed_hosts(root)      # without new sessions the earlier choice is refreshed
        if not hosts:
            print(f"{root}: no recent sessions to choose from; pass --variant HOST=VARIANT")
            failed = True
            continue
        copies = "" if args.user else install.save_copies(root)
        written, kept, problems = install.install(root, hosts, user=args.user, place=_placed(args))
        print(f"{root}: {', '.join(h + ' ' + '+'.join(v) for h, v in hosts.items())}")
        if not args.user and used[root]:
            print(f"  models used: {', '.join(used[root])}")
        if copies:
            print(f"  git does not hold AGENTS.md or CLAUDE.md as they were before this run; copies are in {copies}; "
                  "check compares only with the last commit, so compare the finished docs with these copies yourself")
        for name in written:
            print(f"  wrote {name}")
        for name in kept:
            print(f"  kept {name}: it was changed here; compare it with this repository yourself")
        for problem in problems:
            print(f"  problem: {problem}")
        failed = failed or bool(problems)
        for host in sorted(set(hosts) & set(HOST_NEEDS)):
            print(f"  for the user: {HOST_NEEDS[host]}")
        if not args.user:
            print("  next: write AGENTS.md as .agents/format/docs.md says, then run check")
    return 1 if failed else 0


def _roots(args) -> list:
    if args.all:
        sys.exit(f"{args.command} works on named projects; use --project for each one")
    if args.user:
        return [Path.home()]
    return [Path(scan.toplevel(str(Path(name).expanduser().resolve()))) for name in args.project or ["."]]


def cmd_check(args) -> int:
    code = 0
    for root in _roots(args):
        print(root)
        for name in install.unconverted(root) if not args.user else []:
            print(f"not converted: {name}; write its versions, or say in the report why it was left alone")
        lost = install.lost_lines(root) if not args.user else []
        if lost:
            print(f"not found in the new docs: {len(lost)} line(s) of the last commit. Put each one back if it is a rule or fact of the project; "
                  "otherwise name it in the report as removed, with the reason:")
        for line in lost:
            print(f"  {line}")
        code = max(code, check.show(check.check_project(root)))
    return code


def cmd_uninstall(args) -> int:
    for root in _roots(args):
        if not (root / ".agents/agent-docs.json").is_file():
            sys.exit(f"{root}: not installed here")
        removed, left = install.uninstall(root)
        print(f"{root}: removed {len(removed)} file(s)")
        for item in left:
            print(f"  left {item}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["which", "scan", "plan", "install", "check", "uninstall"])
    parser.add_argument("--project", action="append")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--user", action="store_true")
    parser.add_argument("--days", type=int, default=30)
    parser.add_argument("--host", action="append", choices=list(scan.READERS))
    parser.add_argument("--variant", action="append")
    parser.add_argument("--place", action="append")
    parser.add_argument("--model", default="")
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if args.project and args.all:
        parser.error("use --project or --all, not both")
    try:
        return globals()[f"cmd_{args.command}"](args)
    except PermissionError as error:
        if args.command not in ("install", "uninstall"):
            raise
        sys.exit(sync.refused(error))


if __name__ == "__main__":
    sys.exit(main())
