#!/usr/bin/env python3
"""Write the TEST FIXTURE chart files used only by the headless render test.

Run from app/:  python3 tests/make_fixtures.py

The three mock charts in app/mock/ cover line, heatmap and radar. These
fixtures cover the other chart types (bar, horizontal bar, stacked bar,
scatter, table, treemap) and three broken files that must show the error box.
All values are invented. They are never copied into charts/ and never appear
in a production build.
"""
import json
import pathlib

OUT = pathlib.Path(__file__).resolve().parent / "fixtures" / "charts"

SOURCE = [
    {
        "name": "TEST FIXTURE SOURCE: invented values",
        "url": "https://example.org/test-fixture-not-real",
        "retrieved": "2026-11-07",
    }
]


def fixture(cid, section, ctype, title, data, **extra):
    c = {
        "id": cid,
        "mock": True,
        "section": section,
        "type": ctype,
        "title": f"TEST FIXTURE: {title}",
        "units": "invented test units",
        "data": data,
        "sources": SOURCE,
        "note": "Test fixture for the render test. Every value is invented.",
        "takeaway": "Test takeaway for this fixture. It says nothing about Senegal.",
        "rubric_rows": ["G5"],
        "script": "app/tests/make_fixtures.py",
    }
    c.update(extra)
    return c


def all_fixtures():
    years = [2001, 2002, 2003, 2004, 2005]
    return [
        fixture(
            "fixture-bar", "6", "bar", "grouped bars with two countries",
            {"series": [
                {"name": "Senegal", "iso3": "SEN", "x": ["Cat A", "Cat B", "Cat C", "Cat D"], "y": [1, 2, 3, 4]},
                {"name": "Côte d'Ivoire", "iso3": "CIV", "x": ["Cat A", "Cat B", "Cat C", "Cat D"], "y": [4, 3, 2, 1]},
            ]},
            x_label="Invented category", y_label="Invented value (test units)",
        ),
        fixture(
            "fixture-hbar", "6", "bar", "bars with long category names turn horizontal",
            {"series": [{
                "name": "Invented series",
                "x": [
                    "Invented category with a long name one",
                    "Invented category with a long name two",
                    "Invented category with a long name three",
                    "Invented category with a long name four",
                    "Invented category with a long name five",
                ],
                "y": [5, 10, 15, 20, 25],
            }]},
            x_label="Invented category", y_label="Invented value (test units)",
        ),
        fixture(
            "fixture-stacked-bar", "3", "stacked_bar", "stacked bars over years",
            {"series": [
                {"name": "Invented part one", "x": years, "y": [1, 1, 1, 1, 1]},
                {"name": "Invented part two", "x": years, "y": [2, 2, 2, 2, 2]},
                {"name": "Invented part three", "x": years, "y": [3, 2, 1, 2, 3]},
            ]},
            x_label="Year", y_label="Invented total (test units)",
        ),
        fixture(
            "fixture-scatter", "gravity", "scatter", "bubbles on log axes with labels",
            {"series": [{
                "name": "Invented partners",
                "x": [100, 200, 400, 800, 1600, 3200],
                "y": [64, 32, 16, 8, 4, 2],
                "size": [1, 2, 3, 4, 5, 6],
                "label": ["Test A", "Test B", "Test C", "Test D", "Test E", "Test F"],
            }]},
            x_label="Invented distance (test km, log scale)", y_label="Invented flow (test units, log scale)",
            x_scale="log", y_scale="log",
        ),
        fixture(
            "fixture-table", "7", "table", "table of invented agreements",
            {"columns": ["Invented agreement", "Year in force", "Scope"],
             "rows": [["Test agreement one", 2001, "Goods"],
                      ["Test agreement two", 2005, "Goods and services"],
                      ["Test agreement three", None, "Investment"]]},
        ),
        fixture(
            "fixture-treemap", "5", "treemap", "treemap where parents hold totals",
            {"labels": ["Test total", "Part A", "Part B", "Part A1", "Part A2"],
             "parents": ["", "Test total", "Test total", "Part A", "Part A"],
             "values": [100, 60, 40, 25, 35]},
        ),
        # Broken files. Each one must show the visible error box.
        {
            "id": "fixture-broken-missing",
            "mock": True,
            "section": "9",
            "type": "line",
            "title": "TEST FIXTURE: broken file with missing fields",
            "x_label": "Year",
            "units": "invented test units",
            "data": {"series": [{"name": "Invented", "x": years, "y": [1, 2, 3, 4, 5]}]},
            "sources": [{"name": "TEST FIXTURE SOURCE", "url": "https://example.org/test-fixture-not-real"}],
            "note": "Broken on purpose: no takeaway, no y_label, a source without a date.",
            "rubric_rows": ["G5"],
            "script": "app/tests/make_fixtures.py",
        },
        {
            "id": "fixture-broken-data",
            "mock": True,
            "section": "9",
            "type": "heatmap",
            "title": "TEST FIXTURE: broken heatmap data",
            "x_label": "Invented column",
            "y_label": "Invented row",
            "units": "invented test units",
            "year_slider": True,
            "data": {"x": ["a", "b"], "y": ["r1", "r2"], "z": [[1, 2], [3]], "frames": {"2001": [[1, 2]]}},
            "sources": [{"name": "TEST FIXTURE SOURCE", "url": "javascript:alert(1)", "retrieved": "2026-13-45"}],
            "note": "Broken on purpose: ragged matrix, bad frame, unsafe link, impossible date.",
            "takeaway": "Should never be shown.",
            "rubric_rows": ["G5"],
            "script": "app/tests/make_fixtures.py",
        },
        {
            "id": "fixture-broken-type",
            "mock": True,
            "section": "9",
            "type": "pie",
            "title": "TEST FIXTURE: unknown chart type",
            "units": "invented test units",
            "data": {"labels": ["a"], "values": [1]},
            "sources": SOURCE,
            "note": "Broken on purpose: pie is not an allowed type.",
            "takeaway": "Should never be shown.",
            "rubric_rows": ["G5"],
            "script": "app/tests/make_fixtures.py",
        },
    ]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for c in all_fixtures():
        path = OUT / f"{c['id']}.json"
        path.write_text(json.dumps(c, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"wrote {path.relative_to(OUT.parent.parent)}")


if __name__ == "__main__":
    main()
