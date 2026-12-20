# THT-PDFStrata

> **Layer-Aware PDF Sanitization, Form Freezing & Geometry-Preserving Compression.**  
> *Developed and Maintained by Terra Hydro Technologies (Ravens Vue LLC).*
> 
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25465711.svg)](https://doi.org/10.5281/zenodo.25465711)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Platform: Cross-Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20Windows%20%7C%20macOS-emerald)](https://github.com/THTRVF/tht-pdfstrata)
[![Release: v1.0.0](https://img.shields.io/badge/Release-v1.0.0-cyan)](https://github.com/THTRVF/tht-pdfstrata/releases)

---

### 🚀 Quick Start for Engineers & Reviewers (No Git Required)

#### 1. Download
* Click the green button above or **[Download the Application Package](https://github.com/THTRVF/tht-pdfstrata/archive/refs/heads/main.zip)** and extract it to your working folder.

#### 2. Run the Sanitizer
* Launch the standalone interface (**`pdfstrata-gui`** or double-click the **`pdfstrata.AppImage`**).
* Drag and drop any technical PDF directly into the window.
* Select your active layers:
  * **Freeze Forms:** Bakes interactive fields and markups into permanent, tamper-proof page content.
  * **Scrub Metadata:** Clears tracking history, author names, and software signatures.
  * **Compress Streams:** Compacts file size without degrading vector line work.
  * **Preserve GeoPDF:** Guards embedded spatial coordinate dictionaries.

#### 3. Output Generated
* Output file generated: **`sample_document_strata.pdf`**.
* Ready for immediate legal filing, municipal review, CDOT submittal, or CAD/QGIS viewing.

---

### ⚡ The Problem It Solves

Civil engineers, geotechnical specialists, and regulatory consultants frequently struggle with bloated, fragile PDF documents:
* **Corrupted Sheet Scales:** Generic PDF converters force-resize mixed-sheet sets to Letter size, destroying the 1:1 scale of 11x17 boring logs and 24x36 / 36x48 plan sheets.
* **Stripped Spatial Metadata:** Standard sanitization tools wipe out GeoPDF coordinate dictionaries (`/VP` and `/Measure`), turning intelligent GIS/CAD map plots into dumb raster graphics.
* **Tampering Liabilities:** Unflattened form fields and digital annotations can be altered, extracted, or misrendered across different PDF readers.
* **File Bloat:** Scanned geotechnical records and CAD exports routinely balloon to 80MB+, exceeding agency and court submittal limits.

`THT-PDFStrata` treats documents like the earth: it is **layer-aware**. It isolates and freezes the form layers, scrubs personal tracking metadata, compacts stream dictionaries, and maintains independent page bounding boxes at exact engineering scale.

---

### 🏛️ Standards & Technical Alignment

`THT-PDFStrata` is engineered to support rigorous technical and legal workflows:

* **ISO 32000 Conformance:** Native C-level stream optimization and font deduplication.
* **OGC & Adobe GeoPDF Preservation:** Selectively protects geospatial neatline and coordinate dictionaries so spatial layers remain georeferenced in QGIS, ArcGIS, and AutoCAD Civil 3D.
* **Legal & Evidentiary Freezing:** Bakes interactive `/AcroForm` widgets directly into the appearance stream, rendering documents legally tamper-proof for municipal and court submissions.
* **Scale-Preserving Bounding Boxes:** Processes pages via independent `/MediaBox` and `/CropBox` matrices—preserving 1:1 scale on mixed Letter, Tabloid, Arch D, and Arch E sheet sets.

---

### 📊 Layer-Aware Processing Matrix

| Layer Category | Operation | Technical Mechanism | Resulting Document State |
| :--- | :--- | :--- | :--- |
| **Layer A: Forms** | **Freeze / Flatten** | Bakes widget appearance; strips `/AcroForm` catalog pointer | Tamper-proof, read-only static vectors |
| **Layer B: Privacy** | **Deep Scrub** | Wipes XMP packets, author UUIDs, software signatures, and JS | Sanitized; zero tracking metadata |
| **Layer C: Streams** | **Optimization** | Lossless FlateDeflate; cleans orphaned objects and fonts | 60% to 85% file size reduction |
| **Layer D: Spatial** | **GeoPDF Guard** | Retains `/VP` viewport and `/Measure` coordinate tables | Georeferenced map layers preserved |

---

### 🏔️ Beyond Document Sanitization: Terra Hydro Technologies (THT)

While `THT-PDFStrata` provides rapid document sanitization and stream optimization, modern site development, infrastructure design, and environmental feasibility require understanding the **dynamic physics of the subgrade**.

Static observations and standard 2D borehole logs cannot predict:
* **Piezometric Surges** induced by subsurface barrier grouting or cutoff walls.
* **Matric Suction Collapse** in expansive soil formations (e.g., Pierre Shale).
* **Dynamic Moisture Redistribution** and non-linear differential PVR slab heave.
* **Sulfate and Contaminant Upwelling** into structural building envelopes.

For enterprise-scale, transient thermodynamic groundwater modeling, finite-difference subgrade simulation, and automated DIGGS XML ingestion:

* 🌐 **[Terra Hydro Technologies (THT)](https://terrahydrotechnologies.com)**  
  *Pre-Development Subgrade Intelligence • Vadose Zone Mechanics • Universal Civil 3D / OGC GeoPackage Exports*

* For municipal failure proofs, historical USGS corridor reconstructions, and Title 12 due diligence baselines, visit the **[Ravens Vue Forensics Clearinghouse](https://ravensvueforensics.com)**.

---

### 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

**Developed & Maintained by:** Peggy Foster, Founder & Managing Principal  
**Firm:** Ravens Vue LLC (CAGE: 8J3H5) | Longmont, Colorado  
**Professional Profile:** [Verified LinkedIn](https://www.linkedin.com/in/peggy-foster/) | **Contact:** [peggy@ravensvue.com](mailto:peggy@ravensvue.com)
