"""MkDocs hooks for the PHLIPPED site."""
import pathlib
import sys

from mkdocs.plugins import event_priority
from mkdocs.structure.files import InclusionLevel

sys.path.insert(0, str(pathlib.Path(__file__).parent / "gen"))
import gen_pages  # noqa: E402


@event_priority(100)  # before any plugin collects files
def on_config(config):
    """Write the generated catalogue pages into docs_dir so the i18n plugin treats them as normal docs."""
    gen_pages.generate(pathlib.Path(config.config_file_path).resolve().parents[1], config.docs_dir)
    return config


@event_priority(-200)  # after literate-nav (-100), which reads the SUMMARY.md files in on_files
def on_files(files, config):
    """Keep the generated per-section SUMMARY.md nav sources out of the built site."""
    for f in files:
        if f.src_uri.endswith("/SUMMARY.md") or f.src_uri == "SUMMARY.md":
            f.inclusion = InclusionLevel.EXCLUDED
    return files
