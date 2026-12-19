"""
THT-PDFStrata: Layer-Aware PDF Sanitization, Flattening & Optimization Engine.
Developed and Maintained by Terra Hydro Technologies (Ravens Vue LLC).
"""

import os
import fitz  # PyMuPDF


class StrataEngine:
    def __init__(self, input_path):
        if not os.path.exists(input_path):
            raise FileNotFoundError(f"Input file not found: {input_path}")
        self.input_path = input_path
        self.doc = fitz.open(input_path)
        self.page_count = len(self.doc)

    def get_document_metrics(self):
        """
        Inspects internal layers: page bounding boxes, interactive form fields,
        and embedded GeoPDF coordinate dictionaries.
        """
        metrics = {
            "page_count": self.page_count,
            "has_forms": False,
            "has_geopdf": False,
            "page_dimensions_pt": []
        }

        for page in self.doc:
            rect = page.rect
            metrics["page_dimensions_pt"].append((round(rect.width, 2), round(rect.height, 2)))
            
            # Detect interactive form widgets
            if list(page.widgets()):
                metrics["has_forms"] = True

            # Detect GeoPDF / geospatial viewport dictionaries
            text_dump = page.get_text("rawjson")
            if "/VP" in text_dump or "/Measure" in text_dump:
                metrics["has_geopdf"] = True

        return metrics

    def process_strata(
        self,
        output_path,
        freeze_forms=True,
        scrub_tracking=True,
        compress_streams=True,
        preserve_geopdf=True
    ):
        """
        Executes layer-aware transformation:
        - Layer A (Forms): Freezes interactive form widgets to static vector appearance.
        - Layer B (Privacy): Scrubs personal metadata while guarding GeoPDF spatial tags.
        - Layer C (Compression): Optimizes stream dictionaries without distorting vector geometries.
        """
        # 1. Layer A: Freeze Forms & Annotations into Permanent Page Content
        if freeze_forms:
            for page in self.doc:
                for widget in page.widgets():
                    widget.update()
            if hasattr(self.doc, "bake"):
                self.doc.bake()

        # 2. Layer B: Metadata & Tracking Sanitization
        if scrub_tracking:
            self.doc.scrub(
                attached_files=True,
                clean_pages=True,
                embedded_files=True,
                hidden_text=False,        # Keeps text searchable
                javascript=True,          # Eliminates embedded scripts
                metadata=True,            # Wipes author, software, and creation stamps
                redactions=True,
                thumbnails=True,
                xml_metadata=not preserve_geopdf  # Retains XMP if preserving GeoPDF definitions
            )

        # 3. Layer C: Geometry-Preserving Stream Optimization
        save_kwargs = {
            "deflate": True,
            "garbage": 4 if compress_streams else 3,
            "clean": True
        }

        if compress_streams:
            save_kwargs["deflate_images"] = True
            save_kwargs["deflate_fonts"] = True

        # Write output
        self.doc.save(output_path, **save_kwargs)
        self.doc.close()

        # Return execution analytics
        orig_bytes = os.path.getsize(self.input_path)
        new_bytes = os.path.getsize(output_path)
        reduction_pct = ((orig_bytes - new_bytes) / orig_bytes) * 100 if orig_bytes > 0 else 0

        return {
            "original_kb": round(orig_bytes / 1024, 1),
            "new_kb": round(new_bytes / 1024, 1),
            "reduction_pct": round(reduction_pct, 1)
        }
