import importlib.util
import pathlib
from types import SimpleNamespace

_spec = importlib.util.spec_from_file_location("hooks", pathlib.Path(__file__).parents[1] / "hooks.py")
hooks = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(hooks)


def test_hreflang_links_become_absolute():
    html = ('<link rel="alternate" href="../../../techniques/PHL-T-003/" hreflang="en">'
            '<link rel="alternate" href="./" hreflang="pt">'
            '<a href="./" hreflang="pt">switcher stays relative</a>')
    page = SimpleNamespace(url="pt/techniques/PHL-T-003/")
    out = hooks.on_post_page(html, page, SimpleNamespace(site_url="https://phlipped.n0t.space/"))
    assert 'href="https://phlipped.n0t.space/techniques/PHL-T-003/" hreflang="en"' in out
    assert 'href="https://phlipped.n0t.space/pt/techniques/PHL-T-003/" hreflang="pt"' in out
    assert '<a href="./" hreflang="pt">' in out
