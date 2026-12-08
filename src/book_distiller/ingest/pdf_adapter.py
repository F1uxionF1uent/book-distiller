from __future__ import annotations

from pathlib import Path

from book_distiller.models import ParsedUnit


class PDFAdapter:
    """Docling-backed adapter. Heavy imports and model initialization happen only on use."""

    def parse(self, path: Path, slug: str, rtl_ocr: bool = False) -> list[ParsedUnit]:
        try:
            from docling.datamodel.base_models import InputFormat
            from docling.datamodel.pipeline_options import PdfPipelineOptions
            from docling.document_converter import DocumentConverter, PdfFormatOption
        except ImportError as exc:
            raise RuntimeError("PDF support requires `uv sync --extra pdf` (Docling).") from exc
        options = PdfPipelineOptions(force_full_page_ocr=rtl_ocr)
        converter = DocumentConverter(
            format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=options)}
        )
        document = converter.convert(str(path)).document
        markdown = document.export_to_markdown()
        from book_distiller.ingest.md_adapter import parse_markdown

        units = parse_markdown(markdown, slug)
        # Docling's Markdown exporter preserves Unicode; keep normalization away from BiDi text.
        return units
