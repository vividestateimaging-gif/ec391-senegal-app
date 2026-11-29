"""F-20261126-2 scratch test, not part of the build: page_says() and page_source() are not vacuous."""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "analysis" / "s2"))
import common as c  # noqa: E402


def expect_error(exc, fn, *args):
    try:
        fn(*args)
    except exc as e:
        print(f"ok, raised {exc.__name__}: {str(e)[:110]}")
        return
    raise AssertionError(f"{fn.__name__}{args} did not raise {exc.__name__}")


# A wrong number in an otherwise true sentence must fail.
expect_error(ValueError, c.page_says, c.POVERTY_LINE_PAGE, "which replaces the previous $2.50 poverty line")
expect_error(ValueError, c.page_says, c.CPI_METHOD_PAGE, "only CPI results from 2011 onwards can be compared")
expect_error(ValueError, c.page_says, c.WGI_RELEASE_NOTE_PAGE, "replacing previous governance estimates")
# A file with no manifest row must fail.
expect_error(KeyError, c.page_source, "data/raw/wgi/methodology_2025/no-such-page.html")

# The statement sentence has non-breaking spaces: absent from the raw text, found after whitespace is collapsed.
quote = "After data irregularities on Doing Business 2018 and 2020 were reported internally in June 2020"
raw = (c.ROOT / c.DB_STATEMENT_PAGE).read_text(encoding="utf-8")
print("quote in raw text:", quote in raw)
c.page_says(c.DB_STATEMENT_PAGE, quote)
print("ok, quote found after collapsing whitespace")
print("statement source:", c.db_statement()["source"])
