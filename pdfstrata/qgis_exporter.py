"""
THT-PDFStrata QGIS Integration Module.
Post-processes QGIS Print Layout PDF exports to sanitize, compress,
and protect GeoPDF spatial georeferencing dictionaries.

Developed and Maintained by Terra Hydro Technologies (Ravens Vue LLC).
"""

import os
import sys
from pdfstrata.core import StrataEngine


def sanitize_qgis_export(
    input_pdf_path,
    output_pdf_path=None,
    freeze_layers=True,
    scrub_metadata=True,
    compress=True,
    preserve_geopdf=True
):
    """
    Standard post-processing pipeline for QGIS layout exports:
    - Protects GeoPDF /Neatline, /VP, and /Measure dictionaries.
    - Strips internal QGIS project paths and author hostnames.
    - Flattens complex vector polygon meshes to prevent rendering lag.
    """
    if not os.path.exists(input_pdf_path):
        raise FileNotFoundError(f"Source layout PDF not found: {input_pdf_path}")

    if not output_pdf_path:
        output_pdf_path = input_pdf_path.rsplit(".", 1)[0] + "_strata_clean.pdf"

    engine = StrataEngine(input_pdf_path)
    metrics = engine.get_document_metrics()

    print(f"[*] Processing QGIS Layout: {os.path.basename(input_pdf_path)}")
    print(f"    Pages: {metrics['page_count']} | GeoPDF Detected: {metrics['has_geopdf']}")

    results = engine.process_strata(
        output_path=output_pdf_path,
        freeze_forms=freeze_layers,
        scrub_tracking=scrub_metadata,
        compress_streams=compress,
        preserve_geopdf=preserve_geopdf
    )

    print(f"[✓] QGIS Export Sanitized: {results['original_kb']} KB → {results['new_kb']} KB ({results['reduction_pct']}% reduction)")
    return results


# Optional integration hook for QGIS Python Console / Script Runner
def run_from_qgis_console(layout_name=None):
    """
    Direct invocation hook inside QGIS Desktop.
    Automatically finds the active Print Layout, exports it, and runs Strata.
    """
    try:
        from qgis.core import QgsProject, QgsLayoutExporter
        from qgis.utils import iface

        project = QgsProject.instance()
        layout_manager = project.layoutManager()

        if layout_name:
            layout = layout_manager.layoutByName(layout_name)
        else:
            # Grab first active layout
            layouts = layout_manager.printLayouts()
            if not layouts:
                print("[-] No active Print Layouts found in current QGIS project.")
                return
            layout = layouts[0]

        temp_pdf = os.path.join(QgsProject.instance().homePath(), f"{layout.name()}_raw.pdf")
        final_pdf = os.path.join(QgsProject.instance().homePath(), f"{layout.name()}_strata.pdf")

        # Export raw from QGIS
        exporter = QgsLayoutExporter(layout)
        settings = QgsLayoutExporter.PdfExportSettings()
        settings.exportMetadata = True
        exporter.exportToPdf(temp_pdf, settings)

        # Execute Strata Sanitization
        sanitize_qgis_export(temp_pdf, final_pdf, preserve_geopdf=True)
        print(f"[✓] THT-PDFStrata finished processing layout: {final_pdf}")

    except ImportError:
        print("[-] QGIS core libraries not detected. Run outside QGIS using sanitize_qgis_export().")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
        out_file = sys.argv[2] if len(sys.argv) > 2 else None
        sanitize_qgis_export(input_file, out_file)
    else:
        print("Usage: python3 qgis_exporter.py <exported_layout.pdf> [output.pdf]")
