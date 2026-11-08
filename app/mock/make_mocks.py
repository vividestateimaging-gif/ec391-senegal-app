#!/usr/bin/env python3
"""Write the three MOCK chart files in app/mock/.

Run from app/:  python3 mock/make_mocks.py   (or: npm run mocks)

These charts exist only to test the website. Every value is invented and
follows an obvious pattern (straight lines, constants, zigzags, a
checkerboard). They are never copied into charts/ and never appear in a
production build (npm run build). `npm run dev:mock` shows them.
"""
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent

COMMON = {
    "sources": [
        {
            "name": "MOCK SOURCE: invented test values, not a real dataset",
            "url": "https://example.org/mock-data-not-real",
            "retrieved": "2026-11-07",
        }
    ],
    "note": "MOCK chart for testing the website only. Every value is invented "
    "and follows an obvious pattern. Never cite it.",
    "takeaway": "MOCK takeaway. This sentence only tests where the takeaway sits "
    "under the chart. It says nothing about Senegal.",
    "rubric_rows": ["G5", "X4"],
    "script": "app/mock/make_mocks.py",
}

YEARS = list(range(2001, 2011))


def chart(head, data):
    return {**head, "mock": True, "data": data, **COMMON}


def line():
    def s(name, iso3, y):
        return {"name": name, "iso3": iso3, "x": YEARS, "y": y}

    return chart(
        {
            "id": "mock-line",
            "section": "3",
            "type": "line",
            "title": "MOCK: line chart test with invented numbers",
            "subtitle": "Tests lines, end labels, a missing value and the peer switcher. Not real data.",
            "x_label": "Year",
            "y_label": "Mock index, points (invented)",
            "units": "mock index points (invented, no real meaning)",
            "peer_switcher": True,
        },
        {
            "series": [
                s("Senegal", "SEN", [10, 15, 20, 25, 30, 35, 40, 45, 50, 55]),
                s("Côte d'Ivoire", "CIV", [55, 50, 45, 40, 35, 30, 25, 20, 15, 10]),
                s("Ghana", "GHA", [30] * 10),
                s("Mali", "MLI", [20, 40, 20, 40, None, 40, 20, 40, 20, 40]),
                s("Sub-Saharan Africa", "SSF", [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]),
                s("Benin", "BEN", [50] * 10),
                s("Togo", "TGO", [5, 10] * 5),
                s("Nigeria", "NGA", [60, 55, 50, 45, 40, 35, 30, 25, 20, 15]),
                s("Burkina Faso", "BFA", [25] * 10),
                s("Niger", "NER", [45] * 10),
                s("The Gambia", "GMB", [35, 40] * 5),
            ]
        },
    )


def heatmap():
    groups = [f"Group {g}" for g in "ABCDEF"]
    countries = ["Senegal", "Côte d'Ivoire", "Ghana", "Mali"]
    f2000 = [[2.0 if i == j else 0.5 for j in range(4)] for i in range(6)]
    f2005 = [[1.0] * 4 for _ in range(6)]
    f2005[0][0] = 3.0
    f2010 = [[0.0 if (i + j) % 2 else 2.0 for j in range(4)] for i in range(6)]
    return chart(
        {
            "id": "mock-heatmap",
            "section": "4",
            "type": "heatmap",
            "title": "MOCK: heatmap with a year slider (invented numbers)",
            "subtitle": "Tests the heatmap, the color scale centered on 1 and the year slider. Not real data.",
            "x_label": "Country",
            "y_label": "Product group (invented groups A to F)",
            "units": "mock index, 1 = neutral (invented)",
            "year_slider": True,
        },
        {
            "x": countries,
            "y": groups,
            "zmid": 1,
            "z": f2010,
            "frames": {"2000": f2000, "2005": f2005, "2010": f2010},
        },
    )


def radar():
    axes = [f"Mock dimension {i}" for i in range(1, 7)]

    def r(name, iso3, values):
        return {"name": name, "iso3": iso3, "values": values}

    return chart(
        {
            "id": "mock-radar",
            "section": "2",
            "type": "radar",
            "title": "MOCK: radar chart test (invented numbers)",
            "subtitle": "Tests the radar chart, the rank line and the peer switcher. Not real data.",
            "units": "mock score from 0 to 100 (invented)",
            "peer_switcher": True,
            "rank": {
                "global": 1,
                "global_n": 3,
                "regional": 2,
                "regional_n": 2,
                "year": 2000,
                "index": "the MOCK index",
            },
        },
        {
            "axes": axes,
            "series": [
                r("Senegal", "SEN", [10, 20, 30, 40, 50, 60]),
                r("Côte d'Ivoire", "CIV", [60, 50, 40, 30, 20, 10]),
                r("Ghana", "GHA", [50] * 6),
                r("Mali", "MLI", [20, 80, 20, 80, 20, 80]),
                r("Sub-Saharan Africa", "SSF", [40] * 6),
                r("Togo", "TGO", [90] * 6),
                r("Benin", "BEN", [70] * 6),
            ],
        },
    )


def main():
    for c in (line(), heatmap(), radar()):
        path = HERE / f"{c['id']}.json"
        path.write_text(json.dumps(c, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"wrote {path.name}")


if __name__ == "__main__":
    main()
