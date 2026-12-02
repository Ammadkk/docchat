from pathlib import Path

import pymupdf

from .config import settings


def _needs_ocr(page: pymupdf.Page, text: str) -> bool:
    """A page with (almost) no text layer but an embedded image is a scan."""
    if len(text.strip()) >= settings.ocr_min_page_chars:
        return False
    return bool(page.get_images(full=True))  # skips genuinely blank pages


def _ocr_page(page: pymupdf.Page) -> str:
    from .ocr import ocr_image

    pix = page.get_pixmap(dpi=settings.ocr_dpi, alpha=False)
    return ocr_image(pix.tobytes("png"))


def extract_pages(path: str | Path, ocr: bool | None = None) -> list[dict]:
    """Return [{"page": 1-based page number, "text": str, "ocr": bool}, ...] for every page.

    Pages without a text layer (scans) are OCR'd when OCR is enabled, so mixed PDFs work.
    """
    use_ocr = settings.ocr_enabled if ocr is None else ocr
    pages: list[dict] = []
    with pymupdf.open(path) as doc:
        for i, page in enumerate(doc):
            text = page.get_text("text") or ""
            ocr_used = False
            if use_ocr and _needs_ocr(page, text):
                text = _ocr_page(page)
                ocr_used = True
            pages.append({"page": i + 1, "text": text, "ocr": ocr_used})
    return pages


def has_text(pages: list[dict]) -> bool:
    return any(p["text"].strip() for p in pages)
