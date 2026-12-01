"""Tests for `requirements_appendix`."""

from pathlib import Path

import pytest

from requirements_appendix import (
    OUTPUT,
    Blank,
    BoxEnd,
    BoxStart,
    Fence,
    Heading,
    Label,
    ListItem,
    Problem,
    Text,
    annotation,
    classify,
    main,
    make_requirement,
    parse_lines,
    problems,
    read_chapters,
    read_page,
    render,
    requirements,
    rewrite_link,
    slug,
    summary_pages,
)

SUMMARY = """\
# Table of contents

* [Introduction](README.md)

## Requirements

* [Curriculum](requirements/curriculum/README.md)
  * [Assessment](requirements/curriculum/assessment.md)
  * [Alignment](requirements/curriculum/alignment.md)
* [Learning operations](requirements/ops/README.md)
  * [Training facilities](requirements/ops/training-facilities.md)

## Appendices

* [Requirements](appendices/requirements.md)
* [Elsewhere](https://example.org/page)
"""

ASSESSMENT = """\
# Assessment

Intro text.

## Validity of measurement

{% hint style="success" %}
`CUR-AS-0010` A Vendor **MUST** describe the result.

`CUR-AS-0020` A Vendor **SHOULD** show the [threshold](alignment.md#step-1.-objectives).
{% endhint %}
"""

ALIGNMENT = """\
# Alignment

### Step 1. Objectives

{% hint style="success" %}
`CUR-CA-0010` An Educator **MUST** determine the learning objectives.
{% endhint %}
"""

TRAINING = """\
# Training facilities

{% hint style="success" %}
`OPS-TF-0010` An XR simulation module **MUST** run smoothly.
{% endhint %}

### Physical rooms

{% hint style="success" %}
`OPS-TF-0020` An Educator **MUST** provide a room:

* `OPS-TF-0030` A Room **MUST** have a tracking floor with a:
  * High-contrast pattern;
  * Matte finish.
* `OPS-TF-0040` A Room **MUST NOT** have direct sunlight.
{% endhint %}

### Network connectivity

{% hint style="success" %}
**Size: Home**

* `OPS-TF-0050` An Educator **SHOULD** advise a WiFi 6 router.

**Size: Small**

* `OPS-TF-0060` An Educator **SHOULD** use WiFi 7.
{% endhint %}
"""


def write_sor(root: Path, pages: dict[str, str]) -> Path:
    """Write a small SoR with the given pages (paths relative to `requirements/`).

    Other pages listed in `SUMMARY` get a title only.
    """
    (root / "SUMMARY.md").write_text(SUMMARY, encoding="utf-8")
    (root / "appendices").mkdir()
    given = {f"requirements/{path}": text for path, text in pages.items()}
    for _, path in summary_pages(SUMMARY):
        target = root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(given.get(path, "# Page\n"), encoding="utf-8")
    return root


@pytest.fixture
def sor(tmp_path: Path) -> Path:
    return write_sor(
        tmp_path,
        {
            "curriculum/assessment.md": ASSESSMENT,
            "curriculum/alignment.md": ALIGNMENT,
            "ops/training-facilities.md": TRAINING,
        },
    )


def problems_for(root: Path) -> list[str]:
    return [str(problem) for problem in problems(read_chapters(root))]


# Classification


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("", Blank()),
        ("   ", Blank()),
        ("```mermaid", Fence()),
        ("{% endhint %}", BoxEnd()),
        ('{% hint style="success" %}', BoxStart("success")),
        ('{% hint style="warning" icon="star" %}', BoxStart("warning")),
        ("## Physical rooms", Heading(2, "Physical rooms")),
        ("### **Vision**", Heading(3, "**Vision**")),
        ("`OPS-TF-0010` A module **MUST** run.", Label(0, False, "OPS", "TF", 10, "A module **MUST** run.")),
        ("* `OPS-TF-0030` A Room **MUST** be.", Label(0, True, "OPS", "TF", 30, "A Room **MUST** be.")),
        (
            "  - `ECO-XAPI-0080` A Vendor **SHOULD** send.",
            Label(2, True, "ECO", "XAPI", 80, "A Vendor **SHOULD** send."),
        ),
        ("  * High-contrast pattern;", ListItem(2, "High-contrast pattern;")),
        ("1. First step", ListItem(0, "First step")),
        ("**Size: Home**", Text("**Size: Home**")),
        ("***", Text("***")),
    ],
)
def test_classify_returns_line_kind(raw: str, expected: object) -> None:
    assert classify(raw) == expected


def test_classify_ignores_label_quoted_mid_sentence() -> None:
    assert classify("Each label, such as `ECO-TCC-0010`, is inline code.") == Text(
        "Each label, such as `ECO-TCC-0010`, is inline code."
    )


def test_parse_lines_ignores_headings_in_fenced_code() -> None:
    lines = parse_lines("## Real\n\n```\n## Fake\n```\n\ntext\n")
    assert lines[3].kind == Text("## Fake")
    assert lines[-1].heading == Heading(2, "Real")


def test_parse_lines_ignores_headings_inside_boxes() -> None:
    lines = parse_lines('## Outside\n{% hint style="info" %}\n## Inside\n{% endhint %}\ntext\n')
    assert lines[-1].heading == Heading(2, "Outside")


def test_parse_lines_tracks_box_style() -> None:
    lines = parse_lines('{% hint style="success" %}\n`A-B-0010` x\n{% endhint %}\n')
    assert [line.box for line in lines] == ["success", "success", None]


# Slugs and links


@pytest.mark.parametrize(
    ("title", "expected"),
    [
        ("Physical rooms", "physical-rooms"),
        ("Step 1. Learning objectives", "step-1.-learning-objectives"),
        ("**Vision on simulation-based learning**", "vision-on-simulation-based-learning"),
        ("Using `endpoint_url` and _emphasis_", "using-endpointurl-and-emphasis"),
        ("See [Glossary](../glossary.md)", "see-glossary"),
        ("Learning Tools Interoperability (LTI)", "learning-tools-interoperability-lti"),
        ("Trailing space&#x20;", "trailing-space"),
    ],
)
def test_slug_follows_gitbook_anchors(title: str, expected: str) -> None:
    assert slug(title) == expected


@pytest.mark.parametrize(
    ("target", "expected"),
    [
        ("https://example.org/a#b", "https://example.org/a#b"),
        ("../curriculum/assessment.md#x", "../requirements/curriculum/assessment.md#x"),
        ("training-facilities.md", "../requirements/ops/training-facilities.md"),
        ("#physical-rooms", "../requirements/ops#physical-rooms"),
    ],
)
def test_rewrite_link_makes_targets_relative_to_appendix(target: str, expected: str) -> None:
    assert rewrite_link(target, "requirements/ops") == expected


def test_summary_pages_assigns_top_level_chapter() -> None:
    assert summary_pages(SUMMARY) == [
        ("Introduction", "README.md"),
        ("Curriculum", "requirements/curriculum/README.md"),
        ("Curriculum", "requirements/curriculum/assessment.md"),
        ("Curriculum", "requirements/curriculum/alignment.md"),
        ("Learning operations", "requirements/ops/README.md"),
        ("Learning operations", "requirements/ops/training-facilities.md"),
    ]


# Requirements


def test_requirement_links_to_nearest_heading(sor: Path) -> None:
    page = read_page(sor, "Curriculum", "requirements/curriculum/assessment.md")
    assert [(r.label, r.anchor) for r in page.requirements] == [
        ("CUR-AS-0010", "validity-of-measurement"),
        ("CUR-AS-0020", "validity-of-measurement"),
    ]


def test_requirement_before_any_heading_has_no_anchor(sor: Path) -> None:
    page = read_page(sor, "Learning operations", "requirements/ops/training-facilities.md")
    assert page.requirements[0].label == "OPS-TF-0010"
    assert page.requirements[0].anchor is None


def test_bullet_label_takes_deeper_list_items(sor: Path) -> None:
    page = read_page(sor, "Learning operations", "requirements/ops/training-facilities.md")
    texts = {r.label: r.text for r in page.requirements}
    assert (
        texts["OPS-TF-0030"]
        == "A Room **MUST** have a tracking floor with a:<br>• High-contrast pattern;<br>• Matte finish."
    )
    assert texts["OPS-TF-0040"] == "A Room **MUST NOT** have direct sunlight."


def test_paragraph_label_stops_at_labelled_list(sor: Path) -> None:
    page = read_page(sor, "Learning operations", "requirements/ops/training-facilities.md")
    assert page.requirements[1].text == "An Educator **MUST** provide a room:"


def test_paragraph_label_takes_list_below_it() -> None:
    text = '# P\n{% hint style="success" %}\n`ECO-LTI-0070` Claims:\n\n* One | two\n* Three&#x20;\n{% endhint %}\n'
    found = [make_requirement(*item, "requirements/x/p.md") for item in requirements(parse_lines(text))]
    assert found[0].text == r"Claims:<br>• One \| two<br>• Three"


def test_size_lines_are_not_part_of_requirements(sor: Path) -> None:
    page = read_page(sor, "Learning operations", "requirements/ops/training-facilities.md")
    texts = {r.label: r.text for r in page.requirements}
    assert texts["OPS-TF-0050"] == "An Educator **SHOULD** advise a WiFi 6 router."
    assert texts["OPS-TF-0060"] == "An Educator **SHOULD** use WiFi 7."


# Rendering


def test_render_lists_chapters_and_pages_with_requirements(sor: Path) -> None:
    content = render(read_chapters(sor))
    assert content.startswith("---\nlayout:")
    assert "## Introduction" not in content
    assert "## Curriculum\n\n### Assessment\n\n| Label | Requirement |\n| --- | --- |\n" in content
    assert (
        "| [`CUR-AS-0020`](../requirements/curriculum/assessment.md#validity-of-measurement) | "
        "A Vendor **SHOULD** show the [threshold](../requirements/curriculum/alignment.md#step-1.-objectives). |"
    ) in content
    assert "| [`OPS-TF-0010`](../requirements/ops/training-facilities.md) | " in content


def test_render_sorts_labels_in_each_table(tmp_path: Path) -> None:
    unsorted = """\
# Assessment

{% hint style="success" %}
`CUR-AS-0030` A Vendor **MUST** do the third thing.

`CUR-AS-0010` A Vendor **MUST** do the first thing.

`CUR-AS-0020` A Vendor **MUST** do the second thing.
{% endhint %}
"""
    root = write_sor(tmp_path, {"curriculum/assessment.md": unsorted})
    content = render(read_chapters(root))
    rows = [line for line in content.splitlines() if line.startswith("| [`CUR-AS-")]
    assert [row.split("`")[1] for row in rows] == ["CUR-AS-0010", "CUR-AS-0020", "CUR-AS-0030"]


def test_render_starts_with_toc_of_chapters_and_pages(sor: Path) -> None:
    content = render(read_chapters(sor))
    toc = (
        "* [Curriculum](#curriculum)\n"
        "  * [Assessment](#assessment) (2)\n"
        "  * [Alignment](#alignment) (1)\n"
        "* [Learning operations](#learning-operations)\n"
        "  * [Training facilities](#training-facilities) (6)\n"
    )
    assert "{% endhint %}\n\n" + toc + "\n## Curriculum\n" in content
    assert "[Introduction]" not in content


# Checks


def test_problems_none_for_valid_pages(sor: Path) -> None:
    assert problems_for(sor) == []


def test_problems_reports_duplicate_label(tmp_path: Path) -> None:
    root = write_sor(tmp_path, {"curriculum/assessment.md": ASSESSMENT.replace("CUR-AS-0020", "CUR-AS-0010")})
    found = problems_for(root)
    assert len(found) == 2
    assert all("`CUR-AS-0010` is used more than once" in problem for problem in found)


def test_problems_reports_two_prefixes_on_one_page(tmp_path: Path) -> None:
    root = write_sor(tmp_path, {"curriculum/assessment.md": ASSESSMENT.replace("CUR-AS-0020", "CUR-AX-0020")})
    assert problems_for(root) == ["requirements/curriculum/assessment.md: more than one label prefix: CUR-AS, CUR-AX"]


def test_problems_reports_prefix_on_two_pages(tmp_path: Path) -> None:
    root = write_sor(
        tmp_path,
        {
            "curriculum/assessment.md": ASSESSMENT,
            "curriculum/alignment.md": ALIGNMENT.replace("CUR-CA-0010", "CUR-AS-0030"),
        },
    )
    assert problems_for(root) == [
        (
            "label prefix `CUR-AS` is used on more than one page: "
            "requirements/curriculum/assessment.md, requirements/curriculum/alignment.md"
        )
    ]


def test_problems_reports_mixed_chapter_codes(tmp_path: Path) -> None:
    root = write_sor(
        tmp_path,
        {"curriculum/assessment.md": ASSESSMENT, "curriculum/alignment.md": ALIGNMENT.replace("CUR-CA", "OPS-CA")},
    )
    assert problems_for(root) == ["chapter 'Curriculum' uses more than one chapter code: CUR, OPS"]


def test_problems_reports_label_outside_success_box(tmp_path: Path) -> None:
    text = ASSESSMENT.replace('{% hint style="success" %}\n', "")
    root = write_sor(tmp_path, {"curriculum/assessment.md": text})
    assert problems_for(root) == [
        "requirements/curriculum/assessment.md:7: label outside a success box",
        "requirements/curriculum/assessment.md:9: label outside a success box",
    ]


def test_problems_reports_unlabelled_requirement_with_next_free_label(tmp_path: Path) -> None:
    text = ASSESSMENT.replace("`CUR-AS-0020` ", "")
    root = write_sor(tmp_path, {"curriculum/assessment.md": text})
    assert problems_for(root) == [
        "requirements/curriculum/assessment.md:10: requirement without a label (next free label is `CUR-AS-0020`)"
    ]


def test_problems_ignores_keywords_outside_success_boxes(tmp_path: Path) -> None:
    text = ASSESSMENT + '\n{% hint style="warning" icon="star" %}\n* An Educator **SHOULD** do this.\n{% endhint %}\n'
    root = write_sor(tmp_path, {"curriculum/assessment.md": text})
    assert problems_for(root) == []


def test_annotation_has_file_and_line() -> None:
    problem = Problem("label outside a success box", "requirements/curriculum/assessment.md", 7)
    assert annotation(problem) == (
        "::error file=requirements/curriculum/assessment.md,line=7::"
        "requirements/curriculum/assessment.md:7: label outside a success box"
    )


def test_annotation_has_file_only() -> None:
    problem = Problem("more than one label prefix: CUR-AS, CUR-AX", "requirements/curriculum/assessment.md")
    assert annotation(problem) == (
        "::error file=requirements/curriculum/assessment.md::"
        "requirements/curriculum/assessment.md: more than one label prefix: CUR-AS, CUR-AX"
    )


def test_annotation_without_location() -> None:
    assert annotation(Problem("chapter 'Curriculum' uses more than one chapter code: CUR, OPS")) == (
        "::error::chapter 'Curriculum' uses more than one chapter code: CUR, OPS"
    )


def test_annotation_escapes_special_characters() -> None:
    assert (
        annotation(Problem("100%\ndone", "a,b:c.md", 1))
        == "::error file=a%2Cb%3Ac.md,line=1::a,b:c.md:1: 100%25%0Adone"
    )


# Command line


def test_main_writes_appendix_and_check_passes(sor: Path) -> None:
    assert main(["--root", str(sor), "--check"]) == 1
    assert main(["--root", str(sor)]) == 0
    assert (sor / OUTPUT).exists()
    assert main(["--root", str(sor), "--check"]) == 0


def test_main_validate_ignores_stale_appendix(sor: Path) -> None:
    assert main(["--root", str(sor), "--validate"]) == 0
    assert not (sor / OUTPUT).exists()


def test_main_fails_without_writing_on_problems(tmp_path: Path) -> None:
    root = write_sor(tmp_path, {"curriculum/assessment.md": ASSESSMENT.replace("CUR-AS-0020", "CUR-AS-0010")})
    assert main(["--root", str(root)]) == 1
    assert not (root / OUTPUT).exists()


def test_main_github_reports_annotations(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    root = write_sor(tmp_path, {"curriculum/assessment.md": ASSESSMENT.replace("`CUR-AS-0020` ", "")})
    assert main(["--root", str(root), "--validate", "--github"]) == 1
    assert capsys.readouterr().err.splitlines() == [
        (
            "::error file=requirements/curriculum/assessment.md,line=10::"
            "requirements/curriculum/assessment.md:10: requirement without a label (next free label is `CUR-AS-0020`)"
        ),
        "1 problem(s) found",
    ]
