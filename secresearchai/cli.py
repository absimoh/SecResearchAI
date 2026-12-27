"""Command-line entry point."""

import argparse
import sys
from pathlib import Path

from .agent import OpenAIProvider, run_research
from .io import DataFileError, load_research_input, render_markdown, save_brief
from .validation import InputError


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="secresearch",
        description="Create source-grounded defensive cybersecurity research briefs.",
    )
    parser.add_argument("input", help="Path to a local research input JSON file")
    parser.add_argument("--provider", choices=("template", "openai"), default="template")
    parser.add_argument("--output", default="research-brief.md", help="Markdown report path")
    parser.add_argument("--json-output", help="Optional JSON report path")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        research_input = load_research_input(args.input)
        provider = OpenAIProvider() if args.provider == "openai" else None
        brief = run_research(research_input, provider)
        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(render_markdown(brief), encoding="utf-8")
        if args.json_output:
            save_brief(brief, args.json_output)
        print(f"Research brief saved to: {output}")
        if args.json_output:
            print(f"JSON report saved to: {args.json_output}")
        return 0
    except (DataFileError, InputError, RuntimeError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
