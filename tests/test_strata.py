"""
THT-PDFStrata Test Suite & Sample Verification Engine.
Creates an in-memory dirty sample document (forms, metadata, mixed sheet scales),
executes StrataEngine, and verifies layer sanitization and scale preservation.
"""

import os
import unittest
import fitz  # PyMuPDF
from pdfstrata.core import StrataEngine


class TestStrataEngine(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        """Generates a multi-page test PDF with forms, metadata, and mixed page scales."""
        cls.input_sample = "sample_test_input.pdf"
        cls.output_sample = "sample_test_strata.pdf"

        doc = fitz.open()

        # Page 1: Standard Letter (612 x 792 pt) with Form Field & Metadata
        page1 = doc.new_page(width=612, height=792)
        page1.insert_text((72, 100), "THT-PDFStrata Test Document - Page 1 (Letter)", fontsize=14)
        
        # Add a test form field widget
        widget = fitz.Widget()
        widget.rect = fitz.Rect(72, 120, 250, 150)
        widget.field_name = "Inspector_Signature"
        widget.field_value = "Unflattened Form Field"
        widget.field_type = fitz.PDF_WIDGET_TYPE_TEXT
        page1.add_widget(widget)

        # Page 2: Tabloid / 11x17 Geotech Boring Log Dimension (792 x 1224 pt)
        page2 = doc.new_page(width=1224, height=792)
        page2.insert_text((72, 100), "Geotechnical Plan Sheet / Fold-Out - Page 2 (11x17 Tabloid)", fontsize=16)
        page2.draw_line((72, 120), (1152, 120), color=(0.1, 0.4, 0.8), width=2)

        # Inject sensitive tracking metadata
        doc.set_metadata({
            "author": "Confidential Inspector",
            "title": "Preliminary Forensic Audit",
            "creator": "Internal Desktop Software v4.1"
        })

        doc.save(cls.input_sample)
        doc.close()

    @classmethod
    def tearDownClass(cls):
        """Clean up temporary test artifacts."""
        for f in [cls.input_sample, cls.output_sample]:
            if os.path.exists(f):
                os.remove(f)

    def test_layer_diagnostics(self):
        """Verifies that internal layers and mixed sheet dimensions are accurately detected."""
        engine = StrataEngine(self.input_sample)
        metrics = engine.get_document_metrics()

        self.assertEqual(metrics["page_count"], 2)
        self.assertTrue(metrics["has_forms"])
        # Verify page 1 is Letter and page 2 is Tabloid
        self.assertEqual(metrics["page_dimensions_pt"][0], (612.0, 792.0))
        self.assertEqual(metrics["page_dimensions_pt"][1], (1224.0, 792.0))

    def test_sanitization_pipeline(self):
        """Executes full Strata pipeline and validates form freezing, scrubbing, and scale retention."""
        engine = StrataEngine(self.input_sample)
        results = engine.process_strata(
            output_path=self.output_sample,
            freeze_forms=True,
            scrub_tracking=True,
            compress_streams=True,
            preserve_geopdf=True
        )

        self.assertTrue(os.path.exists(self.output_sample))
        self.assertGreater(results["original_kb"], 0)

        # Inspect resulting sanitized document
        clean_doc = fitz.open(self.output_sample)

        # 1. Verify Layer A: Forms are frozen (zero interactive widgets remaining)
        has_widgets = any(list(page.widgets()) for page in clean_doc)
        self.assertFalse(has_widgets, "Form fields were not frozen into static vectors.")

        # 2. Verify Layer B: Author metadata was scrubbed clean
        meta = clean_doc.metadata
        self.assertEqual(meta.get("author", ""), "", "Author tracking metadata was not scrubbed.")

        # 3. Verify Scale Preservation: Bounding boxes were not crushed
        p1_rect = clean_doc[0].rect
        p2_rect = clean_doc[1].rect
        self.assertEqual((p1_rect.width, p1_rect.height), (612.0, 792.0), "Page 1 Letter scale altered.")
        self.assertEqual((p2_rect.width, p2_rect.height), (1224.0, 792.0), "Page 2 Tabloid scale altered.")

        clean_doc.close()
        print(f"\n[✓] Strata Test Passed: {results['original_kb']} KB -> {results['new_kb']} KB ({results['reduction_pct']}% reduction)")


if __name__ == "__main__":
    unittest.main()
