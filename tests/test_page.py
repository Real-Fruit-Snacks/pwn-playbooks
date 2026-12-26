"""The project page's generated parts follow the tree: docs/art/make-page.py --check passes."""

import hashlib
import importlib.util
import re

from conftest import REPO

_spec = importlib.util.spec_from_file_location("make_page", REPO / "docs" / "art" / "make-page.py")
make_page = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(make_page)

PAGE = (REPO / "docs" / "index.html").read_text(encoding="utf-8")


def test_the_page_is_up_to_date():
    assert make_page.render(PAGE) == PAGE, "run python docs/art/make-page.py"


def test_the_page_lists_every_playbook_once():
    files, _ = make_page.build.playbook_files(REPO)
    names = re.findall(r'<li><code>([a-z0-9-]+)</code> <span>', PAGE)
    assert sorted(names) == sorted(f.stem for f in files)


def test_every_folder_has_a_name_on_the_page():
    files, _ = make_page.build.playbook_files(REPO)
    folders = {f.parent.relative_to(REPO / "playbooks").as_posix() for f in files}
    assert folders <= set(make_page.FOLDERS)


def test_the_page_names_the_newest_release():
    changelog = (REPO / "CHANGELOG.md").read_text(encoding="utf-8")
    newest = make_page.newest_release(changelog)
    assert set(re.findall(r'<span data-gen="version">([^<]*)</span>', PAGE)) == {newest}


def test_a_title_loses_its_folder_name():
    out = make_page.playbooks_html({"06-privesc/linux": [("sudo", "Linux privesc: sudo")]})
    assert "<li><code>sudo</code> <span>Sudo</span></li>" in out


def test_each_stylesheet_and_script_is_named_by_its_content():
    # a browser that has yesterday's file must not use it with today's page
    named = re.findall(r'<(?:link rel="stylesheet" href|script src)="([^"]+)"', PAGE)
    assert [name.partition("?")[0] for name in named] == [
        "rfs.css", "rfs-components.css", "styles.css", "script.js",
    ]
    for name in named:
        file, _, query = name.partition("?")
        # as git stores it, so a checkout with Windows line endings gives the same digits
        content = (REPO / "docs" / file).read_text(encoding="utf-8").encode("utf-8")
        assert query == "v=" + hashlib.sha256(content).hexdigest()[:12], file


def test_every_local_file_the_page_and_its_sheet_name_is_there():
    named = re.findall(r'(?:href|src)="(?!https?:|#|mailto:|\./)([^"]+)"', PAGE)
    named += re.findall(r"url\(([^)]+)\)", (REPO / "docs" / "styles.css").read_text(encoding="utf-8"))
    assert "favicon.ico" in named
    for name in named:
        path, _, fragment = name.partition("#")
        file = REPO / "docs" / path.partition("?")[0]
        assert file.is_file(), name
        if fragment:
            assert f'id="{fragment}"' in file.read_text(encoding="utf-8"), name


def test_the_brand_stylesheets_are_the_same_kit():
    kit = (REPO / "docs" / "rfs-components.css").read_text(encoding="utf-8").split("\n", 1)[0]
    version = re.search(r"Kit (v[0-9.]+[0-9])", kit)
    assert version
    notes = (REPO / "docs" / "DESIGN.md").read_text(encoding="utf-8")
    assert f"rfs-brand {version[1]}," in notes
