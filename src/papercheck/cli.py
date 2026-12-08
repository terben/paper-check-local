"""Command line: paper-check prepare | run | testcases | config."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import config as config_mod

EXAMPLE = Path(__file__).resolve().parent / "data" / "config.example.toml"


def cmd_prepare(a):
    from .prepare import prepare
    out = Path(a.output) if a.output else Path(a.main).with_name(Path(a.main).stem + "_prepared.tex")
    info = prepare(Path(a.main), out, engine=a.engine, numbers=not a.no_numbers, verify=a.verify)
    print(f"{out}: {info}")


def cmd_run(a):
    from .agent import claude_md_above
    from .pipeline import Run
    cfg = config_mod.load(a.config)
    paper = Path(a.paper).resolve()
    run_dir = Path(a.output).resolve() if a.output else \
        (Path(cfg["paths"]["runs_dir"]).expanduser().resolve() / paper.stem)
    found = claude_md_above(run_dir)
    if found and not a.allow_claude_md:
        sys.exit(f"Claude Code would load {found[0]} into the agents' context (it reads CLAUDE.md files in the "
                 f"working directory and all parents). Choose an output directory outside that tree, or pass "
                 f"--allow-claude-md.")
    if a.prepare:
        from .prepare import prepare
        prepared = run_dir / f"{paper.stem}.tex"
        run_dir.mkdir(parents=True, exist_ok=True)
        print(f"prepare: {prepare(paper, prepared)}")
        paper = prepared
    Run(cfg, paper, run_dir).run(stop_after=a.stop_after)


def cmd_testcases(a):
    from .testcases import build
    build(Path(a.dest), a.papers or None, verify=a.verify)


def cmd_config(a):
    if a.show:
        import json
        print(json.dumps(config_mod.load(a.show if a.show != "-" else None), indent=1))
    else:
        print(EXAMPLE.read_text(encoding="utf-8"), end="")


def main(argv=None):
    ap = argparse.ArgumentParser(prog="paper-check", description="Error check of LaTeX papers with local LLMs.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("prepare", help="make one self-contained, comment-free, number-annotated .tex file")
    p.add_argument("main", help="main .tex file of the paper (its directory must contain the .bbl and inputs)")
    p.add_argument("-o", "--output", help="output file (default: <main>_prepared.tex next to it)")
    p.add_argument("--engine", default="auto", choices=["auto", "pdflatex", "latex"],
                   help="LaTeX engine used to determine the printed numbers (default: guess)")
    p.add_argument("--no-numbers", action="store_true", help="do not compile; no number annotations")
    p.add_argument("--verify", action="store_true",
                   help="check that the prepared file typesets to the same text as the original")
    p.set_defaults(func=cmd_prepare)

    p = sub.add_parser("run", help="run the check pipeline on a (prepared) .tex file")
    p.add_argument("paper", help="prepared .tex file (or the main file of a paper together with --prepare)")
    p.add_argument("-c", "--config", help="TOML configuration file (default: built-in defaults)")
    p.add_argument("-o", "--output", help="run directory (default: <paths.runs_dir>/<paper name>)")
    p.add_argument("--prepare", action="store_true", help="prepare the paper first (see 'prepare')")
    p.add_argument("--stop-after", choices=["candidates", "merge", "refute"], help="stop after this stage")
    p.add_argument("--allow-claude-md", action="store_true",
                   help="run even if a CLAUDE.md lies in the run directory or above")
    p.set_defaults(func=cmd_run)

    p = sub.add_parser("testcases", help="download the four test papers from arXiv and plant the test errors")
    p.add_argument("dest", help="directory for the test cases (must not be visible to the agents' key search: "
                                "keep it outside this repository)")
    p.add_argument("papers", nargs="*", help="subset, e.g. paper_A paper_D")
    p.add_argument("--verify", action="store_true")
    p.set_defaults(func=cmd_testcases)

    p = sub.add_parser("config", help="print the example configuration (or --show FILE: the effective one)")
    p.add_argument("--show", metavar="FILE", help="print the effective configuration of FILE ('-' = defaults)")
    p.set_defaults(func=cmd_config)

    a = ap.parse_args(argv)
    a.func(a)


if __name__ == "__main__":
    main()
