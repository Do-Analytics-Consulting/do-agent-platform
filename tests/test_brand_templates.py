from __future__ import annotations

import hashlib
import zipfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "templates" / "do-analytics"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest().upper()


def load_manifest() -> dict:
    return yaml.safe_load((TEMPLATES / "manifest.yaml").read_text(encoding="utf-8"))


def test_brand_template_assets_match_manifest() -> None:
    manifest = load_manifest()
    assert manifest["status"] == "active"
    for asset in manifest["assets"]:
        path = TEMPLATES / asset["file"]
        assert path.is_file(), asset["file"]
        assert sha256(path) == asset["sha256"]


def test_word_packages_have_expected_content_types() -> None:
    docx = TEMPLATES / "documents" / "Do_Analytics_Template_Corporativo.docx"
    dotx = TEMPLATES / "documents" / "Do_Analytics_Template_Corporativo.dotx"
    with zipfile.ZipFile(docx) as package:
        assert package.testzip() is None
        assert "word/document.xml" in package.namelist()
        content_types = package.read("[Content_Types].xml").decode("utf-8")
        assert "wordprocessingml.document.main+xml" in content_types
    with zipfile.ZipFile(dotx) as package:
        assert package.testzip() is None
        assert "word/document.xml" in package.namelist()
        content_types = package.read("[Content_Types].xml").decode("utf-8")
        assert "wordprocessingml.template.main+xml" in content_types


def test_presentation_package_contains_34_slides() -> None:
    pptx = TEMPLATES / "presentations" / "Apresentacao_Comercial_Do_Analytics_2026.pptx"
    with zipfile.ZipFile(pptx) as package:
        assert package.testzip() is None
        slides = [
            name
            for name in package.namelist()
            if name.startswith("ppt/slides/slide") and name.endswith(".xml")
        ]
        assert len(slides) == 34


def test_shared_skills_reference_office_templates() -> None:
    doc_skill = (ROOT / "skills" / "shared" / "do-doc" / "SKILL.md").read_text(encoding="utf-8")
    slides_skill = (ROOT / "skills" / "shared" / "do-slides" / "SKILL.md").read_text(encoding="utf-8")
    brand_skill = (ROOT / "skills" / "shared" / "do-brand" / "SKILL.md").read_text(encoding="utf-8")
    assert "Do_Analytics_Template_Corporativo.dotx" in doc_skill
    assert "Apresentacao_Comercial_Do_Analytics_2026.pptx" in slides_skill
    assert "office-templates.md" in brand_skill
