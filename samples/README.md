# THT-PDFStrata Sample Files

This directory contains verified sample files for testing the **THT-PDFStrata** layer-aware sanitization and scale-preservation pipeline.

---

## What the Sample Demonstrates

* **`sample_input.pdf`** (Source Test File):
  * **Page 1 (8.5x11 Letter):** Contains an unflattened, interactive AcroForm signature field and author tracking metadata.
  * **Page 2 (11x17 Tabloid):** Contains a geotechnical cross-section profile with vector linework to demonstrate that large-format engineering sheets are **not** crushed or resized to Letter size.

---

## How to Test

### 1. Using the Desktop Interface:
1. Launch the app (`pdfstrata-gui`).
2. Drag `samples/sample_input.pdf` directly into the drop zone.
3. Keep all layers checked (Freeze Forms, Scrub Metadata, Compress Streams, Preserve GeoPDF).
4. Click **Process & Sanitize PDF**.

### 2. Using the Command Line:
```bash
# Execute full sanitization pipeline on the sample
pdfstrata samples/sample_input.pdf --all -o samples/sample_output_strata.pdf

# Inspect the sample's internal layer metrics and sheet dimensions
pdfstrata samples/sample_input.pdf --info
