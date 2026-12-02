"""OCR for scanned PDF pages, using RapidOCR (PaddleOCR models on ONNX Runtime).

Free, offline and unlimited. Runs on the same onnxruntime as the embeddings, so it needs no
PyTorch and works under Windows Smart App Control. The ONNX models ship inside the
`rapidocr` wheel, so nothing is downloaded at runtime.
"""

import logging
import threading

from .config import settings

log = logging.getLogger("docchat.ocr")

_engine = None
_lock = threading.Lock()


class OCRUnavailable(RuntimeError):
    """RapidOCR could not be imported or initialised."""


def _get_engine():
    """Build the engine once; ingestion runs in background threads, hence the lock."""
    global _engine
    with _lock:
        if _engine is None:
            try:
                from rapidocr import RapidOCR
            except Exception as exc:  # ImportError, or a DLL blocked by Smart App Control
                raise OCRUnavailable(
                    f"OCR engine is not available ({exc}). Install it with: pip install rapidocr"
                ) from exc
            logging.getLogger("RapidOCR").setLevel(logging.WARNING)
            _engine = RapidOCR()
        return _engine


def ocr_image(png_bytes: bytes) -> str:
    """Recognise text in one page image. Lines come back in top-to-bottom, left-to-right order."""
    result = _get_engine()(png_bytes)
    texts = getattr(result, "txts", None)
    if not texts:
        return ""
    scores = getattr(result, "scores", None)
    if scores is None:
        scores = [1.0] * len(texts)
    lines = [
        t.strip()
        for t, s in zip(texts, scores, strict=False)
        if t and t.strip() and s >= settings.ocr_min_confidence
    ]
    return "\n".join(lines)
