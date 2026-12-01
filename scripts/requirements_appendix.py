# /// script
# requires-python = ">=3.14"
# ///
"""Generate the requirements appendix from the labelled requirements.

Every page linked from `SUMMARY.md` is scanned, in `SUMMARY.md` order.
A requirement is a line inside a `{% hint style="success" %}` box
that starts with a label such as `` `CUR-AS-0030` ``.
The appendix lists the requirements per chapter and page,
one table per page sorted by label,
each label linked to the section that holds its box,
after a table of contents of those chapters and pages.

Usage:
    python scripts/requirements_appendix.py             # write appendices/requirements.md
    python scripts/requirements_appendix.py --check     # fail if out of date or a check fails
    python scripts/requirements_appendix.py --validate  # only run the checks

Add `--github` in GitHub Actions to report problems as error annotations,
which GitHub shows on the changed lines of a pull request.
"""

import argparse
import posixpath
import re
import sys
from collections import Counter
from collections.abc import Iterable, Iterator, Sequence
from dataclasses import dataclass, replace
from itertools import accumulate, dropwhile, groupby, islice, takewhile
from pathlib import Path
from typing import override
from urllib.parse import unquote

OUTPUT = "appendices/requirements.md"

FRONTMATTER = """\
---
layout:
  width: default
  title:
    visible: true
  description:
    visible: false
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: true
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
  anchors:
    visible: true
---
"""

INTRO = """\
# Requirements

This appendix lists all requirements of the SoR per chapter and page.
Each label links to the section that holds the requirement.

{% hint style="info" %}
This page is generated from the requirement pages after every change on `main`.
Do not edit it here: change the requirement on its own page instead.
{% endhint %}
"""

SUMMARY_ENTRY = re.compile(r"^(?P<indent>\s*)[*-]\s+\[(?P<title>[^\]]+)\]\((?P<path>[^)\s]+)\)")
HEADING = re.compile(r"^(?P<marks>#{1,6})\s+(?P<title>.+?)\s*#*\s*$")
BOX_START = re.compile(r'^\s*\{%\s*hint\s+style="(?P<style>[^"]+)"')
BOX_END = re.compile(r"^\s*\{%\s*endhint\s*%\}")
FENCE = re.compile(r"^\s*(?:```|~~~)")
LABEL = re.compile(
    r"^(?P<indent>\s*)(?:(?P<bullet>[*-])\s+)?"
    r"`(?P<chapter>[A-Z][A-Z0-9]*)-(?P<page>[A-Z][A-Z0-9]*)-(?P<number>\d{4})`\s+(?P<text>.+)$"
)
LIST_ITEM = re.compile(r"^(?P<indent>\s*)(?:[*-]|\d+\.)\s+(?P<text>.+)$")
KEYWORD = re.compile(r"\*\*(?:MUST|SHOULD|MAY)(?: NOT)?\*\*")
LINK = re.compile(r"\[(?P<text>[^\]]*)\]\((?P<target>[^)\s]+)\)")
EXTERNAL = re.compile(r"^[a-z][a-z0-9+.-]*:", re.IGNORECASE)
SPACE_ENTITY = "&#x20;"


# Line kinds: the sum type `Kind` that `classify` returns.


@dataclass(frozen=True, slots=True)
class Heading:
    level: int
    title: str


@dataclass(frozen=True, slots=True)
class BoxStart:
    style: str


@dataclass(frozen=True, slots=True)
class BoxEnd:
    pass


@dataclass(frozen=True, slots=True)
class Label:
    indent: int
    bullet: bool
    chapter: str
    page: str
    number: int
    text: str


@dataclass(frozen=True, slots=True)
class ListItem:
    indent: int
    text: str


@dataclass(frozen=True, slots=True)
class Fence:
    pass


@dataclass(frozen=True, slots=True)
class Text:
    text: str


@dataclass(frozen=True, slots=True)
class Blank:
    pass


type Kind = Heading | BoxStart | BoxEnd | Label | ListItem | Fence | Text | Blank


# Records


@dataclass(frozen=True, slots=True)
class Context:
    """State after a line: inside a fence, the hint box style, and the nearest heading outside boxes."""

    in_fence: bool
    box: str | None
    heading: Heading | None


@dataclass(frozen=True, slots=True)
class Line:
    number: int
    kind: Kind
    box: str | None
    heading: Heading | None


@dataclass(frozen=True, slots=True)
class Requirement:
    label: str
    prefix: str
    chapter_code: str
    number: int
    text: str
    anchor: str | None
    line: int


@dataclass(frozen=True, slots=True)
class Page:
    path: str
    title: str
    chapter: str
    lines: tuple[Line, ...]
    requirements: tuple[Requirement, ...]


@dataclass(frozen=True, slots=True)
class Chapter:
    title: str
    pages: tuple[Page, ...]


@dataclass(frozen=True, slots=True)
class Problem:
    """A failed check, with the page and line it is about when there is one."""

    message: str
    path: str | None = None
    line: int | None = None

    @override
    def __str__(self) -> str:
        location = ":".join(str(part) for part in (self.path, self.line) if part is not None)
        return f"{location}: {self.message}" if location else self.message


# Parsing


def classify(raw: str) -> Kind:
    """Classify one Markdown line, without regard to its context."""
    match raw:
        case _ if not raw.strip():
            return Blank()
        case _ if FENCE.match(raw):
            return Fence()
        case _ if BOX_END.match(raw):
            return BoxEnd()
        case _ if m := BOX_START.match(raw):
            return BoxStart(m["style"])
        case _ if m := HEADING.match(raw):
            return Heading(len(m["marks"]), m["title"])
        case _ if m := LABEL.match(raw):
            return Label(
                indent=len(m["indent"]),
                bullet=m["bullet"] is not None,
                chapter=m["chapter"],
                page=m["page"],
                number=int(m["number"]),
                text=m["text"].strip(),
            )
        case _ if m := LIST_ITEM.match(raw):
            return ListItem(len(m["indent"]), m["text"].strip())
        case _:
            return Text(raw.strip())


START = Context(in_fence=False, box=None, heading=None)


def step(context: Context, kind: Kind) -> Context:
    """Return the context after a line of the given kind."""
    match context, kind:
        case Context(in_fence=True), Fence():
            return replace(context, in_fence=False)
        case Context(in_fence=True), _:
            return context
        case _, Fence():
            return replace(context, in_fence=True)
        case _, BoxStart(style=style):
            return replace(context, box=style)
        case _, BoxEnd():
            return replace(context, box=None)
        case Context(box=None), Heading(level=level) if level >= 2:
            return replace(context, heading=kind)
        case _:
            return context


def parse_lines(text: str) -> tuple[Line, ...]:
    """Classify each line and attach its context; lines in fenced code become text."""
    raws = text.splitlines()
    kinds = [classify(raw) for raw in raws]
    contexts = list(accumulate(kinds, step, initial=START))
    return tuple(
        Line(
            number=number,
            kind=Text(raw.strip()) if before.in_fence and not isinstance(kind, Fence) else kind,
            box=after.box,
            heading=after.heading,
        )
        for number, (raw, kind, before, after) in enumerate(
            zip(raws, kinds, contexts[:-1], contexts[1:], strict=True), 1
        )
    )


def slug(title: str) -> str:
    """Return the GitBook anchor for a heading title."""
    plain = LINK.sub(r"\g<text>", title.replace(SPACE_ENTITY, " "))
    plain = re.sub(r"\*\*|__|[_`*]", "", plain).strip().lower()
    return re.sub(r"[^\w .-]|_", "", plain).replace(" ", "-")


def continuation(label: Label, rest: Sequence[Line]) -> list[str]:
    """Return the unlabelled list items that complete a requirement.

    For a bullet label these are the following items indented deeper than it;
    for a paragraph label, the list directly below it.
    """
    items = (
        takewhile(lambda line: isinstance(line.kind, ListItem) and line.kind.indent > label.indent, rest)
        if label.bullet
        else takewhile(
            lambda line: isinstance(line.kind, ListItem),
            dropwhile(lambda line: isinstance(line.kind, Blank), rest),
        )
    )
    return [kind.text for line in items if isinstance(kind := line.kind, ListItem)]


def requirements(lines: Sequence[Line]) -> Iterator[tuple[Label, int, Heading | None, list[str]]]:
    """Yield each labelled requirement in a success box with its line number, heading and sub-items."""
    return (
        (kind, line.number, line.heading, continuation(kind, lines[index + 1 :]))
        for index, line in enumerate(lines)
        if isinstance(kind := line.kind, Label) and line.box == "success"
    )


def rewrite_link(target: str, page_dir: str) -> str:
    """Make a relative link target on a page in `page_dir` relative to the appendix instead."""
    output_dir = posixpath.dirname(OUTPUT)
    match target:
        case _ if EXTERNAL.match(target):
            return target
        case _ if target.startswith("#"):
            return posixpath.relpath(page_dir, output_dir) + target
        case _:
            path, hash_mark, anchor = target.partition("#")
            resolved = posixpath.normpath(posixpath.join(page_dir, path))
            return posixpath.relpath(resolved, output_dir) + hash_mark + anchor


def cell_text(text: str, page_path: str) -> str:
    """Prepare requirement text for a table cell."""
    linked = LINK.sub(lambda m: f"[{m['text']}]({rewrite_link(m['target'], page_path)})", text)
    return linked.replace(SPACE_ENTITY, " ").strip().replace("|", r"\|")


def make_requirement(label: Label, number: int, heading: Heading | None, items: list[str], path: str) -> Requirement:
    page_dir = posixpath.dirname(path)
    body = cell_text(label.text, page_dir) + "".join(f"<br>• {cell_text(item, page_dir)}" for item in items)
    return Requirement(
        label=f"{label.chapter}-{label.page}-{label.number:04d}",
        prefix=f"{label.chapter}-{label.page}",
        chapter_code=label.chapter,
        number=label.number,
        text=body,
        anchor=slug(heading.title) if heading else None,
        line=number,
    )


def page_title(lines: Sequence[Line], fallback: str) -> str:
    titles = (kind.title for line in lines if isinstance(kind := line.kind, Heading) and kind.level == 1)
    return next(titles, fallback).replace(SPACE_ENTITY, " ").strip()


def read_page(root: Path, chapter: str, path: str) -> Page:
    lines = parse_lines((root / path).read_text(encoding="utf-8"))
    return Page(
        path=path,
        title=page_title(lines, path),
        chapter=chapter,
        lines=lines,
        requirements=tuple(make_requirement(*found, path) for found in requirements(lines)),
    )


def summary_pages(summary: str) -> list[tuple[str, str]]:
    """Return (chapter title, page path) for each local page linked from `SUMMARY.md`, in order.

    The chapter of a page is its top-level bullet.
    """
    entries = [
        (len(m["indent"]), m["title"], unquote(m["path"]))
        for raw in summary.splitlines()
        if (m := SUMMARY_ENTRY.match(raw))
    ]
    chapters = islice(
        accumulate(entries, lambda chapter, entry: entry[1] if entry[0] == 0 else chapter, initial=""), 1, None
    )
    return [
        (chapter, path.partition("#")[0])
        for chapter, (_, _, path) in zip(chapters, entries, strict=True)
        if not EXTERNAL.match(path) and path.partition("#")[0] != OUTPUT
    ]


def read_chapters(root: Path) -> list[Chapter]:
    """Read all pages from `SUMMARY.md`, grouped per chapter, keeping empty ones."""
    pages = [
        read_page(root, chapter, path)
        for chapter, path in summary_pages((root / "SUMMARY.md").read_text(encoding="utf-8"))
    ]
    return [Chapter(title, tuple(group)) for title, group in groupby(pages, key=lambda page: page.chapter)]


# Checks


def next_free(page: Page) -> str:
    prefixes = Counter(requirement.prefix for requirement in page.requirements).most_common(1)
    if not prefixes:
        return "this page has no labels yet"
    prefix = prefixes[0][0]
    highest = max(requirement.number for requirement in page.requirements if requirement.prefix == prefix)
    return f"next free label is `{prefix}-{(highest // 10 + 1) * 10:04d}`"


def line_problems(page: Page) -> Iterator[Problem]:
    """Report labels outside success boxes and unlabelled requirements inside them."""
    for line in page.lines:
        match line.kind:
            case Label() if line.box != "success":
                yield Problem("label outside a success box", page.path, line.number)
            case Label() | Heading() | BoxStart() | BoxEnd():
                pass
            case ListItem(text=text) | Text(text=text) if line.box == "success" and KEYWORD.search(text):
                yield Problem(f"requirement without a label ({next_free(page)})", page.path, line.number)
            case _:
                pass


def duplicates[T](values: Iterable[T]) -> list[T]:
    return [value for value, count in Counter(values).items() if count > 1]


def page_problems(pages: Sequence[Page]) -> Iterator[Problem]:
    """Report duplicate labels and label prefixes that do not match one page each."""
    all_requirements = [(page, requirement) for page in pages for requirement in page.requirements]
    yield from (
        Problem(f"label `{requirement.label}` is used more than once", page.path, requirement.line)
        for label in duplicates(requirement.label for _, requirement in all_requirements)
        for page, requirement in all_requirements
        if requirement.label == label
    )
    prefixes = {page.path: sorted({requirement.prefix for requirement in page.requirements}) for page in pages}
    yield from (
        Problem(f"more than one label prefix: {', '.join(found)}", path)
        for path, found in prefixes.items()
        if len(found) > 1
    )
    yield from (
        Problem(
            f"label prefix `{prefix}` is used on more than one page: "
            + ", ".join(path for path, found in prefixes.items() if prefix in found)
        )
        for prefix in duplicates(prefix for found in prefixes.values() for prefix in found)
    )


def chapter_problems(chapter: Chapter) -> Iterator[Problem]:
    """Report pages of one chapter that use different chapter codes."""
    codes = sorted({requirement.chapter_code for page in chapter.pages for requirement in page.requirements})
    if len(codes) > 1:
        yield Problem(f"chapter {chapter.title!r} uses more than one chapter code: {', '.join(codes)}")


def problems(chapters: Sequence[Chapter]) -> list[Problem]:
    pages = [page for chapter in chapters for page in chapter.pages]
    return [
        *(problem for page in pages for problem in line_problems(page)),
        *page_problems(pages),
        *(problem for chapter in chapters for problem in chapter_problems(chapter)),
    ]


def annotation(problem: Problem) -> str:
    """Format a problem as a GitHub Actions error annotation.

    The message keeps the location, so the job log still shows where the problem is.
    """
    escaped = str(problem).replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
    properties = ",".join(
        f"{key}={str(value).replace('%', '%25').replace(':', '%3A').replace(',', '%2C')}"
        for key, value in (("file", problem.path), ("line", problem.line))
        if value is not None
    )
    return f"::error {properties}::{escaped}" if properties else f"::error::{escaped}"


# Rendering


def render_page(page: Page) -> str:
    """Render the table of a page's requirements, sorted by label.

    The sort is numeric per prefix, so it does not depend on zero padding.
    `page.requirements` keeps document order for the checks.
    """
    target = posixpath.relpath(page.path, posixpath.dirname(OUTPUT))
    rows = "".join(
        f"| [`{requirement.label}`]({target}{f'#{requirement.anchor}' if requirement.anchor else ''}) | {requirement.text} |\n"
        for requirement in sorted(page.requirements, key=lambda requirement: (requirement.prefix, requirement.number))
    )
    return f"### {page.title}\n\n| Label | Requirement |\n| --- | --- |\n{rows}"


def with_requirements(chapters: Iterable[Chapter]) -> list[Chapter]:
    """Return the chapters that have requirements, each with only its pages that have requirements."""
    return [
        Chapter(chapter.title, pages)
        for chapter in chapters
        if (pages := tuple(page for page in chapter.pages if page.requirements))
    ]


def render_toc(chapters: Sequence[Chapter]) -> str:
    """Render a nested list linking to each chapter and page section, with the number of requirements per page."""
    return "".join(
        f"* [{chapter.title}](#{slug(chapter.title)})\n"
        + "".join(f"  * [{page.title}](#{slug(page.title)}) ({len(page.requirements)})\n" for page in chapter.pages)
        for chapter in chapters
    )


def render(chapters: Sequence[Chapter]) -> str:
    """Render the appendix; chapters and pages without requirements are left out."""
    shown = with_requirements(chapters)
    sections = [f"## {chapter.title}\n\n" + "\n".join(render_page(page) for page in chapter.pages) for chapter in shown]
    return "\n".join([FRONTMATTER, INTRO, render_toc(shown), *sections])


# Command line


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent, help="SoR root directory")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--check", action="store_true", help="write nothing; fail if the appendix is out of date or a check fails"
    )
    mode.add_argument("--validate", action="store_true", help="write nothing; fail if a check fails")
    parser.add_argument("--github", action="store_true", help="report problems as GitHub Actions error annotations")
    args = parser.parse_args(argv)
    root: Path = args.root
    output = root / OUTPUT

    chapters = read_chapters(root)
    if found := problems(chapters):
        lines = [annotation(problem) if args.github else str(problem) for problem in found]
        print(*lines, f"{len(found)} problem(s) found", sep="\n", file=sys.stderr)
        return 1
    if args.validate:
        print("no problems found")
        return 0
    content = render(chapters)
    current = output.read_text(encoding="utf-8") if output.exists() else None
    if content == current:
        print(f"{OUTPUT} is up to date")
        return 0
    if args.check:
        print(f"{OUTPUT} is out of date; run scripts/requirements_appendix.py", file=sys.stderr)
        return 1
    output.write_text(content, encoding="utf-8")
    print(f"wrote {OUTPUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
