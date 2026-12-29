"""A page that is replacing itself must be waited for, not thrown away.

Dec 27-28 2026: Fowler, USC Pacific Asia Museum and IAMLA were lost to
"Unable to retrieve content because the page is navigating".
"""
import pytest

from scrapers.utils.render_cli import NAVIGATION_RETRIES, _read, _render

NAVIGATING = ("Page.content: Unable to retrieve content because the page is "
              "navigating and changing the content.")


class FakePage:
    def __init__(self, failures, message=NAVIGATING):
        self.failures, self.message, self.reads = failures, message, 0

    def content(self):
        self.reads += 1
        if self.reads <= self.failures:
            raise RuntimeError(self.message)
        return "<html>calendar</html>"

    def title(self):
        return "Events"

    def goto(self, *a, **k): pass
    def wait_for_load_state(self, *a, **k): pass
    def wait_for_timeout(self, *a): pass
    def close(self): pass


class FakeContext:
    def __init__(self, page):
        self.page = page

    def new_page(self):
        return self.page


def test_a_reloading_page_is_read_again():
    assert _render(FakeContext(FakePage(2)), "https://x.test") == "<html>calendar</html>"


def test_a_page_that_never_settles_gives_up():
    page = FakePage(999)
    assert _render(FakeContext(page), "https://x.test") is None
    assert page.reads == NAVIGATION_RETRIES + 1


def test_other_errors_are_not_retried():
    page = FakePage(999, "Target closed")
    with pytest.raises(RuntimeError):
        _read(page, "content")
    assert page.reads == 1
