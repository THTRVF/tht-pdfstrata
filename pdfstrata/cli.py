"""
THT-PDFStrata Command Line Interface.
Run headless in automated scripts, terminal pipelines, or server backends.
"""

import sys
import argparse
from pdfstrata.core import StrataEngine


def main():
    parser = argparse.ArgumentParser(
        description="THT-PDFStrata: Layer-Aware PDF Sanitizer & Optimizer (Terra Hydro Technologies)"
    )
    parser.add_argument("input", help="Path to input PDF file")
    parser.add_argument("-o", "--output", help="Path to output PDF file")
    parser.add_argument("-f", "--freeze", action="store_true", help="Freeze form fields & make tamper-proof")
    parser.add_argument("-s", "--scrub", action="store_true", help="Scrub tracking metadata and XML packets")
    parser.add_argument("-c", "--compress", action="store_true", help="Compress streams & compact file size")
    parser.add_argument("--preserve-geopdf", action="store_true", default=True, help="Protect GeoPDF spatial tags (default: True)")
    parser.add_argument("--all", action="store_true", help="Execute Freeze + Scrub + Compress in a single pass")
    parser.add_argument("--info", action="store_true", help="Inspect and display internal PDF layer metrics")

    args = parser.parse_args()

    try:
        engine = StrataEngine(args.input)
    except Exception as e:
        print(f"[-] Error loading PDF: {e}")
        sys.exit(1)

    # Info mode: Display layers & page metrics
    if args.info:
        metrics = engine.get_document_metrics()
        print("\n=== THT-PDFStrata Layer Diagnostics ===")
        print(f"Total Pages: {metrics['page_count']}")
        print(f"Interactive Forms Detected: {metrics['has_forms']}")
        print(f"GeoPDF Dictionaries Detected: {metrics['has_geopdf']}")
        print("Page Geometries (Width x Height pt):")
        for idx, dim in enumerate(metrics["page_dimensions_pt"]):
            print(f"  Page {idx + 1}: {dim[0]} x {dim[1]} pt")
        print("=======================================\n")
        if not args.output and not args.all:
            return

    if args.all:
        args.freeze = True
        args.scrub = True
        args.compress = True

    if not args.output:
        args.output = args.input.rsplit(".", 1)[0] + "_strata.pdf"

    print(f"[*] Processing '{args.input}' -> '{args.output}'...")
    results = engine.process_strata(
        output_path=args.output,
        freeze_forms=args.freeze,
        scrub_tracking=args.scrub,
        compress_streams=args.compress,
        preserve_geopdf=args.preserve_geopdf
    )

    print(f"[✓] Success: {results['original_kb']} KB -> {results['new_kb']} KB ({results['reduction_pct']}% reduction)")


if __name__ == "__main__":
    main()
