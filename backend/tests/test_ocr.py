"""OCR fallback for scanned PDF pages (RapidOCR on ONNX Runtime)."""

import pymupdf
import pytest

from docchat import ocr
from docchat.pdf_loader import extract_pages, has_text

SENTENCE = "Quarterly revenue grew 14% to 4.2 million in 2024."
TEXT_PAGE = "This page has a real text layer, so it must never be sent to the OCR engine."


def _text_page(doc: pymupdf.Document, text: str = TEXT_PAGE) -> None:
    doc.new_page().insert_text((72, 100), text, fontsize=14)


def _scanned_page(doc: pymupdf.Document, text: str = SENTENCE) -> None:
    """Add a page that is only an image of text (no text layer), like a scan."""
    src = pymupdf.open()
    page = src.new_page()
    page.insert_text((72, 100), text, fontsize=16)
    pix = page.get_pixmap(dpi=200)
    scan = doc.new_page(width=page.rect.width, height=page.rect.height)
    scan.insert_image(scan.rect, pixmap=pix)


@pytest.fixture
def fake_ocr(monkeypatch):
    calls: list[int] = []

    def fake(png_bytes: bytes) -> str:
        calls.append(len(png_bytes))
        return "FAKE OCR TEXT"

    monkeypatch.setattr(ocr, "ocr_image", fake)
    return calls


def _save(tmp_path, build) -> str:
    doc = pymupdf.open()
    build(doc)
    path = tmp_path / "doc.pdf"
    doc.save(path)
    return str(path)


def test_text_pdf_is_never_ocrd(tmp_path, fake_ocr):
    path = _save(tmp_path, _text_page)
    pages = extract_pages(path)
    assert fake_ocr == []
    assert pages[0]["ocr"] is False
    assert "real text layer" in pages[0]["text"]


def test_mixed_pdf_ocrs_only_scanned_pages(tmp_path, fake_ocr):
    def build(doc):
        _text_page(doc)
        _scanned_page(doc)
        _text_page(doc)

    pages = extract_pages(_save(tmp_path, build))
    assert [p["ocr"] for p in pages] == [False, True, False]
    assert pages[1]["text"] == "FAKE OCR TEXT"
    assert len(fake_ocr) == 1


def test_blank_page_without_image_is_skipped(tmp_path, fake_ocr):
    pages = extract_pages(_save(tmp_path, lambda doc: doc.new_page()))
    assert fake_ocr == []
    assert pages[0]["ocr"] is False
    assert not has_text(pages)


def test_ocr_can_be_disabled(tmp_path, fake_ocr, monkeypatch):
    monkeypatch.setattr("docchat.pdf_loader.settings.ocr_enabled", False)
    pages = extract_pages(_save(tmp_path, _scanned_page))
    assert fake_ocr == []
    assert not has_text(pages)


def test_real_rapidocr_reads_a_scanned_page(tmp_path):
    pages = extract_pages(_save(tmp_path, _scanned_page))
    assert pages[0]["ocr"] is True
    text = pages[0]["text"].lower()
    assert "quarterly revenue" in text
    assert "2024" in text
