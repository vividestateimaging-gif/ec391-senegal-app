#!/usr/bin/env python3
"""Write the TEST FIXTURE chart files used only by the headless render test.

Run from app/:  python3 tests/make_fixtures.py

The three mock charts in app/mock/ cover line, heatmap and radar. These
fixtures cover the other chart types (bar, horizontal bar, stacked bar,
scatter, table, treemap), three broken files that must show the error box,
and the optional fields the app draws (T4.1a): forecast series with
preliminary_x, preliminary continuation series, events with and without a y,
reference lines, "YYYY-MM" months, long string x labels, a rank with no
worldwide rank and checklist ids in rubric_rows. Two of them still carry the
retired pending_clearance field (one known id, one unknown), so the render
test can check that it shows nothing now that the fallbacks are final
(F-20261129-13). Charts in charts/ may not carry it. The T4.2
fixtures cover the peer switcher and the color rules (several series of one
country, measure groups, band edges, references, a fixed set, one peer, region
and world, a country named in the takeaway, preliminary points under the
switcher) and a year slider whose takeaway names a middle year. The zero
fixtures (F-20261125-16) put values of exactly 0 next to missing values
(null) in grouped, horizontal and stacked bars and in lines.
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
        # Optional fields the app draws (T4.1a). All on the case study page.
        fixture(
            "fixture-forecast", "9", "line", "forecast series, estimate years, one event line",
            {"series": [
                {"name": "Senegal", "iso3": "SEN", "x": list(range(2015, 2026)),
                 "y": [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]},
                {"name": "Senegal outlook (test)", "iso3": "SEN", "x": [2023, 2024, 2025, 2026, 2027, 2028],
                 "y": [10, 11, 13, 14, 15, 16], "dash": "dot", "forecast": True},
                {"name": "Côte d'Ivoire", "iso3": "CIV", "x": list(range(2015, 2026)),
                 "y": [6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6]},
            ]},
            x_label="Year", y_label="Invented level (test units)",
            preliminary_x=[2025, 2026, 2027, 2028],
            events=[{"id": "t1", "x": 2021, "date": "2021-06-11", "label": "Test line event",
                     "description": "Invented event drawn as a dotted vertical line.", "priority": "core",
                     "sources": ["TEST FIXTURE SOURCE"]}],
            rank={"global": None, "global_n": 0, "regional": 3, "regional_n": 9, "year": 2025,
                  "index": "Test index (1 = best, region only)"},
            # Retired field, kept so the render test checks that it shows nothing.
            pending_clearance=["G1.8"],
            rubric_rows=["9.2", "X2"],
        ),
        fixture(
            "fixture-preliminary", "9", "line", "a preliminary point that keeps its country color",
            {"series": [
                {"name": "Senegal", "iso3": "SEN", "x": list(range(2018, 2025)), "y": [1, 2, 3, 4, 5, 6, 7]},
                {"name": "Senegal, 2025 preliminary", "iso3": "SEN", "x": [2024, 2025], "y": [7, 2],
                 "preliminary": True, "dash": "dot"},
                {"name": "Côte d'Ivoire", "iso3": "CIV", "x": list(range(2018, 2026)), "y": [4, 4, 4, 4, 4, 4, 4, 5]},
            ]},
            x_label="Year", y_label="Invented share (test units)",
            preliminary_x=[2025],
            # Retired field with an unknown id: it must show nothing, never the id.
            pending_clearance=["T9.9"],
        ),
        fixture(
            "fixture-prelim-bar", "9", "stacked_bar", "a lighter hatched preliminary bar",
            {"series": [
                {"name": "Senegal, final data", "iso3": "SEN", "x": [2021, 2022, 2023, 2024], "y": [3, 4, 5, 6]},
                {"name": "Senegal, 2025 preliminary", "iso3": "SEN", "x": [2025], "y": [1], "preliminary": True},
            ]},
            x_label="Year", y_label="Invented flow (test units)",
            preliminary_x=[2025],
        ),
        fixture(
            "fixture-monthly", "9", "stacked_bar", "months written YYYY-MM, a dashed line over bars, three events",
            {"series": [
                {"name": "Test part one", "iso3": "SEN",
                 "x": [f"{y}-{m:02d}" for y in (2024, 2025) for m in range(1, 13)][:18],
                 "y": [None, None] + [float(v % 5 + 1) for v in range(16)]},
                {"name": "Test part two", "iso3": "SEN",
                 "x": [f"{y}-{m:02d}" for y in (2024, 2025) for m in range(1, 13)][:18],
                 "y": [2.0] * 18},
                {"name": "Test line over the bars", "iso3": "SEN", "dash": "dot",
                 "x": [f"{y}-{m:02d}" for y in (2024, 2025) for m in range(1, 13)][:18],
                 "y": [4.0] * 18},
            ]},
            x_label="Month", y_label="Invented value (test units)",
            events=[
                {"id": "m1", "x": "2024-03", "date": "2024-03-05", "label": "Test month event one",
                 "description": "Invented.", "priority": "core", "sources": []},
                {"id": "m2", "x": "2024-09", "date": "2024-09", "label": "Test month event two",
                 "description": "Invented.", "priority": "core", "sources": []},
                {"id": "m3", "x": "2025-02", "date": "2025-02", "label": "Test month event three",
                 "description": "Invented.", "priority": "core", "sources": []},
            ],
        ),
        fixture(
            "fixture-points", "9", "line", "numbered events on the line and a reference line",
            {"series": [{"name": "Senegal", "iso3": "SEN", "x": list(range(2000, 2011)),
                         "y": [10, 9, 8, 9, 10, 11, 12, 13, 14, 15, 16]}]},
            x_label="Year", y_label="Invented income (test units)",
            events=[
                {"id": "p1", "x": 2000, "date": "2000", "label": "Test first point", "description": "Invented.",
                 "priority": "core", "y": 10, "same_year_index": 0, "sources": []},
                {"id": "p2", "x": 2002, "date": "3 Mar 2002", "label": "Test low point", "description": "Invented.",
                 "priority": "core", "y": 8, "same_year_index": 0, "sources": []},
                {"id": "p3", "x": 2010, "date": "2010", "label": "Test same year A", "description": "Invented.",
                 "priority": "core", "y": 16, "same_year_index": 0, "sources": []},
                {"id": "p4", "x": 2010, "date": "2010", "label": "Test same year B", "description": "Invented.",
                 "priority": "optional", "y": 16, "same_year_index": 1, "sources": []},
            ],
            reference_lines=[{"axis": "y", "value": 10, "label": "Test 2000 level"}],
        ),
        fixture(
            "fixture-mixed-x", "9", "stacked_bar", "year labels plus one long text label",
            {"series": [
                {"name": "Test product one", "iso3": "SEN",
                 "x": ["2021", "2022", "2023", "2024", "2025 (test country's own report)"], "y": [1, 2, 3, 4, 5]},
                {"name": "Test product two", "iso3": "SEN",
                 "x": ["2021", "2022", "2023", "2024", "2025 (test country's own report)"], "y": [2, 2, 2, 2, 2]},
            ]},
            x_label="Year (2025 = the test report)", y_label="Invented exports (test units)",
        ),
        # Peer switcher, colors and year slider (T4.2). On the FDI page (section 6)
        # except the slider fixture, which sits with the mock heatmap (section 4).
        fixture(
            "fixture-variants", "6", "line", "two sources per country and a median, with the switcher",
            {"series": [
                {"name": "Senegal: test source A", "iso3": "SEN", "x": years, "y": [5, 6, 7, 8, 9]},
                {"name": "Côte d'Ivoire: test source A", "iso3": "CIV", "x": years, "y": [4, 5, 6, 7, 8]},
                {"name": "Senegal: test source B", "iso3": "SEN", "x": years, "y": [3, 4, 5, 6, 7]},
                {"name": "Côte d'Ivoire: test source B", "iso3": "CIV", "x": years, "y": [2, 3, 4, 5, 6]},
                {"name": "Ghana: test source B", "iso3": "GHA", "x": years, "y": [1, 2, 3, 4, 5]},
                {"name": "Benin: test source B", "iso3": "BEN", "x": years, "y": [6, 6, 6, 6, 6]},
                {"name": "Median of test economies", "x": years, "y": [4, 4, 5, 5, 6]},
            ]},
            x_label="Year", y_label="Invented share (test units)",
            peer_switcher=True,
        ),
        fixture(
            "fixture-measures", "6", "line", "one country, measures grouped by name",
            {"series": [
                {"name": "Imports: test source A", "iso3": "SEN", "x": years, "y": [10, 11, 12, 13, 14]},
                {"name": "Imports: test source B", "iso3": "SEN", "x": years, "y": [9, 10, 11, 12, 13]},
                {"name": "Exports: test source A", "iso3": "SEN", "x": years, "y": [5, 6, 7, 8, 9]},
                {"name": "Exports: test source B", "iso3": "SEN", "x": years, "y": [4, 5, 6, 7, 8]},
                {"name": "Test total (first source)", "iso3": "SEN", "x": years, "y": [2, 2, 3, 3, 4]},
                {"name": "Test total (second source)", "iso3": "SEN", "x": years, "y": [1, 2, 2, 3, 3],
                 "style": "dashed"},
            ]},
            x_label="Year", y_label="Invented value (test units)",
        ),
        fixture(
            "fixture-band", "6", "line", "an estimate with its band, a second estimate, two benchmarks",
            {"series": [
                {"name": "Test estimate", "iso3": "SEN", "x": years, "y": [-2, -2.1, -2.2, -2.1, -2]},
                {"name": "95% band, lower", "iso3": "SEN", "x": years, "y": [-2.5, -2.6, -2.7, -2.6, -2.5], "dash": "dot"},
                {"name": "95% band, upper", "iso3": "SEN", "x": years, "y": [-1.5, -1.6, -1.7, -1.6, -1.5], "dash": "dot"},
                {"name": "Test second estimate", "iso3": "SEN", "x": years, "y": [-1, -1.1, -1.2, -1.1, -1]},
                {"name": "Class benchmark (test)", "x": years, "y": [-1.3] * 5, "dash": "dash"},
                {"name": "Second benchmark (test)", "x": years, "y": [-0.5] * 5, "dash": "dash"},
            ]},
            x_label="Year", y_label="Invented elasticity (test units)",
        ),
        fixture(
            "fixture-fixed-set", "6", "bar", "a fixed set of economies, two outside the peer list",
            {"series": [
                {"name": "Senegal", "iso3": "SEN", "x": ["Measure one", "Measure two"], "y": [3, 4]},
                {"name": "Côte d'Ivoire", "iso3": "CIV", "x": ["Measure one", "Measure two"], "y": [2, 5]},
                {"name": "Nigeria", "iso3": "NGA", "x": ["Measure one", "Measure two"], "y": [4, 1]},
                {"name": "South Africa", "iso3": "ZAF", "x": ["Measure one", "Measure two"], "y": [5, 2]},
                {"name": "Median of the test set", "x": ["Measure one", "Measure two"], "y": [3.5, 3]},
            ]},
            x_label="Invented measure", y_label="Invented value (test units)",
            peer_switcher=True,
        ),
        fixture(
            "fixture-one-peer", "6", "line", "Senegal and one peer, so no switcher",
            {"series": [
                {"name": "Senegal", "iso3": "SEN", "x": years, "y": [1, 2, 3, 4, 5]},
                {"name": "Côte d'Ivoire", "iso3": "CIV", "x": years, "y": [2, 3, 4, 5, 6]},
            ]},
            x_label="Year", y_label="Invented value (test units)",
            peer_switcher=True,
        ),
        fixture(
            "fixture-world", "6", "line", "region and world aggregates, a country named in the takeaway",
            {"series": [
                {"name": "Senegal", "iso3": "SEN", "x": years, "y": [5, 6, 7, 8, 9]},
                {"name": "Côte d'Ivoire", "iso3": "CIV", "x": years, "y": [4, 5, 6, 7, 8]},
                {"name": "Ghana", "iso3": "GHA", "x": years, "y": [3, 4, 5, 6, 7]},
                {"name": "Mali", "iso3": "MLI", "x": years, "y": [2, 3, 4, 5, 6]},
                {"name": "Sub-Saharan Africa (test aggregate)", "iso3": "SSF", "x": years, "y": [4, 4, 4, 4, 4]},
                {"name": "World (test aggregate)", "iso3": "WLD", "x": years, "y": [6, 6, 6, 6, 6]},
                {"name": "Benin", "iso3": "BEN", "x": years, "y": [1, 1, 2, 2, 3]},
                {"name": "Niger", "iso3": "NER", "x": years, "y": [1, 2, 2, 3, 3]},
                {"name": "Nigeria", "iso3": "NGA", "x": years, "y": [7, 7, 8, 8, 9]},
            ]},
            x_label="Year", y_label="Invented value (test units)",
            peer_switcher=True,
            takeaway="Test takeaway: Senegal stays above Niger in every test year. It says nothing real.",
        ),
        fixture(
            "fixture-switcher-prelim", "6", "line", "2025 preliminary for every country, with the switcher",
            {"series": [
                {"name": "Senegal", "iso3": "SEN", "x": [2021, 2022, 2023, 2024], "y": [2, 3, 4, 5]},
                {"name": "Senegal, 2025 preliminary", "iso3": "SEN", "x": [2024, 2025], "y": [5, 1],
                 "preliminary": True, "dash": "dot"},
                {"name": "Côte d'Ivoire", "iso3": "CIV", "x": [2021, 2022, 2023, 2024, 2025], "y": [3, 3, 3, 3, 4]},
                {"name": "Benin", "iso3": "BEN", "x": [2021, 2022, 2023, 2024, 2025], "y": [1, 1, 2, 2, 6]},
                {"name": "Sub-Saharan Africa (test aggregate)", "iso3": "SSF", "x": [2021, 2022, 2023, 2024, 2025],
                 "y": [2, 2, 2, 3, 3]},
            ]},
            x_label="Year", y_label="Invented flow (test units)",
            preliminary_x=[2025],
            peer_switcher=True,
        ),
        # Values of exactly 0 next to missing values (null), on the FDI page
        # (section 6). A 0 must be visibly different from a null: a "0" at the
        # axis in grouped bars, a key line in stacked bars, a point at zero in
        # lines (a lone value gets a dot). A null draws nothing. The 0.01 bar is
        # tiny but not 0, so it gets no label.
        fixture(
            "fixture-zero-bar", "6", "bar", "a 0 and a missing value in grouped bars",
            {"series": [
                {"name": "Senegal", "iso3": "SEN", "x": ["Cat A", "Cat B", "Cat C", "Cat D"], "y": [3, 0, None, -1]},
                {"name": "Côte d'Ivoire", "iso3": "CIV", "x": ["Cat A", "Cat B", "Cat C", "Cat D"], "y": [2, None, 0, 0.01]},
            ]},
            x_label="Invented category", y_label="Invented value (test units)",
        ),
        fixture(
            "fixture-zero-hbar", "6", "bar", "a 0 and a missing value in horizontal bars",
            {"series": [
                {"name": "Invented report one", "x": [
                    "Invented economy with a long name one",
                    "Invented economy with a long name two",
                    "Invented economy with a long name three",
                    "Invented economy with a long name four",
                ], "y": [5, 0, None, 2]},
                {"name": "Invented report two", "x": [
                    "Invented economy with a long name one",
                    "Invented economy with a long name two",
                    "Invented economy with a long name three",
                    "Invented economy with a long name four",
                ], "y": [None, 4, 0, 0.01]},
            ]},
            x_label="Invented economy", y_label="Invented value (test units)",
        ),
        fixture(
            "fixture-zero-stacked", "6", "stacked_bar", "a 0 and a missing value in stacked bars",
            {"series": [
                {"name": "Invented part one", "x": years, "y": [1, 1, 1, 1, 1]},
                {"name": "Invented part two", "x": years, "y": [None, 0, 2, 0, 1]},
                {"name": "Invented part three", "x": years, "y": [2, 2, 2, 2, 2]},
            ]},
            x_label="Year", y_label="Invented total (test units)",
        ),
        fixture(
            "fixture-zero-line", "6", "line", "zeros, gaps and lone values in lines",
            {"series": [
                {"name": "Senegal", "iso3": "SEN", "x": list(range(2001, 2016)),
                 "y": [2, 0, 0, None, 3, None, 1, 0, 1, 2, 2, 2, 2, 2, 4]},
                {"name": "Côte d'Ivoire", "iso3": "CIV", "x": list(range(2001, 2016)),
                 "y": [1, 1, None, 0, None, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]},
            ]},
            x_label="Year", y_label="Invented value (test units)",
        ),
        fixture(
            "fixture-slider", "4", "heatmap", "year slider that opens on the year the takeaway names",
            {"x": ["Test country one", "Test country two"],
             "y": ["Test row A", "Test row B"],
             "z": [[1.5, 0.5], [0.25, 3]],
             "frames": {"2001": [[1, 1], [1, 1]], "2005": [[2, 0.5], [0.5, 2]], "2009": [[1.5, 0.5], [0.25, 3]]},
             "zmid": 1},
            x_label="Invented country", y_label="Invented row",
            year_slider=True,
            takeaway="Test takeaway: in 2005 the invented row A leads. It says nothing real.",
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
