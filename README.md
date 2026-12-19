# THT-PDFStrata

> **Layer-Aware PDF Sanitization, Form Freezing & Geometry-Preserving Compression.**  
> *Developed and Maintained by Terra Hydro Technologies (Ravens Vue LLC).*

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Platform: Cross-Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20Windows%20%7C%20macOS-emerald)](https://github.com/THTRVF/tht-pdfstrata)
[![PyPI version](https://img.shields.io/badge/version-1.0.0-cyan)](https://github.com/THTRVF/tht-pdfstrata)

---

## Overview

For decades, working with technical PDFs in engineering, geotechnical, and legal workflows has been a fractured experience. Commercial software frequently bloats file sizes, corrupts mixed-sheet page scales, strips vital geospatial metadata, and fails to properly freeze interactive form fields for legal compliance.

**THT-PDFStrata** is an open-source, layer-aware document engine engineered specifically to solve the technical PDF bottleneck. Built on native C-level rendering engines, it processes complex geotechnical reports, CAD plan sets, and government forms in milliseconds without cloud dependencies or external tracking.

---

## Core Capabilities (The Strata Architecture)

* **Layer A — Form Freezing & Tamper-Proofing:** Freezes interactive AcroForm fields, digital widgets, and markup annotations into permanent, static page content streams. Eliminates submission rejections and accidental field tampering.
* **Layer B — Tracking & Metadata Sanitization:** Deep-scrubs author UUIDs, software signatures, editing timestamps, and embedded tracking XML packets while selectively protecting GeoPDF coordinate dictionaries.
* **Layer C — Stream & Geometry Optimization:** Executes stream compaction and font deduplication, shrinking 80MB+ scanned reports by 60–85% without rasterizing sharp vector linework.
* **Spatial & Scale Preservation:** Unlike generic tools that force-resize documents to Letter size, THT-PDFStrata maintains independent page bounding boxes (`/MediaBox` and `/CropBox`), preserving 11x17 boring logs and 24x36 / 36x48 engineering fold-outs at exact 1:1 scale.
* **QGIS Integration:** Includes a companion post-processing module that hooks directly into QGIS Print Layouts to export clean, sanitized GeoPDFs.

---

## Installation

### Method 1: Using pip
```bash
pip install tht-pdfstrata
### Method 2: From Source
```bash
git clone https://github.com/THTRVF/tht-pdfstrata.git
cd tht-pdfstrata
pip install .
