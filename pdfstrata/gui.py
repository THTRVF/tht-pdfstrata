"""
THT-PDFStrata Desktop GUI.
Cross-platform, drag-and-drop layer-aware PDF sanitization interface.
Developed by Terra Hydro Technologies (Ravens Vue LLC).
"""

import sys
import os
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QCheckBox, QFileDialog, QMessageBox, QFrame,
    QProgressBar
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QDragEnterEvent, QDropEvent
from pdfstrata.core import StrataEngine


class StrataDropZone(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAcceptDrops(True)
        self.setFrameStyle(QFrame.StyledPanel | QFrame.Sunken)
        self.setStyleSheet("""
            QFrame {
                border: 2px dashed #334155;
                border-radius: 10px;
                background-color: #0F172A;
                min-height: 130px;
            }
            QFrame:hover {
                border-color: #0EA5E9;
                background-color: #1E293B;
            }
        """)

        layout = QVBoxLayout(self)
        self.label = QLabel("Drag & Drop PDF Here\n— or click to select file —")
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setStyleSheet("color: #94A3B8; font-size: 14px; font-weight: 600;")
        layout.addWidget(self.label)

    def mousePressEvent(self, event):
        self.window().browse_file()

    def dragEnterEvent(self, event: QDragEnterEvent):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()

    def dropEvent(self, event: QDropEvent):
        urls = event.mimeData().urls()
        if urls:
            file_path = urls[0].toLocalFile()
            if file_path.lower().endswith(".pdf"):
                self.window().load_file(file_path)
            else:
                QMessageBox.warning(self, "Invalid File", "THT-PDFStrata only accepts .pdf files.")


class PDFStrataWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("THT-PDFStrata | Layer-Aware PDF Sanitizer")
        self.resize(500, 560)
        self.selected_file = None
        self.engine = None

        # THT Enterprise Dark Palette (Slate / Cyan / Emerald)
        self.setStyleSheet("""
            QMainWindow { background-color: #0B0F19; }
            QLabel { color: #E2E8F0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
            QCheckBox {
                color: #CBD5E1;
                font-size: 13px;
                spacing: 10px;
            }
            QCheckBox::indicator {
                width: 18px;
                height: 18px;
                border-radius: 4px;
                border: 1px solid #475569;
                background: #1E293B;
            }
            QCheckBox::indicator:checked {
                background: #0EA5E9;
                border-color: #0EA5E9;
            }
            QPushButton#ActionBtn {
                background-color: #0EA5E9;
                color: #FFFFFF;
                font-weight: 700;
                font-size: 14px;
                border-radius: 6px;
                padding: 12px;
                border: none;
            }
            QPushButton#ActionBtn:hover {
                background-color: #0284C7;
            }
            QPushButton#ActionBtn:disabled {
                background-color: #334155;
                color: #64748B;
            }
        """)

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(16)

        # Header
        header_layout = QHBoxLayout()
        title = QLabel("THT-PDFStrata")
        title.setStyleSheet("font-size: 20px; font-weight: 800; color: #38BDF8;")
        badge = QLabel("v1.0.0")
        badge.setStyleSheet("font-size: 11px; color: #94A3B8; background: #1E293B; padding: 2px 6px; border-radius: 4px;")
        header_layout.addWidget(title)
        header_layout.addWidget(badge)
        header_layout.addStretch()
        layout.addLayout(header_layout)

        subtitle = QLabel("Layer-Aware PDF Sanitization, Flattening & Geometry Optimization")
        subtitle.setStyleSheet("font-size: 12px; color: #64748B;")
        layout.addWidget(subtitle)

        # Drop Zone
        self.drop_zone = StrataDropZone(self)
        layout.addWidget(self.drop_zone)

        # Diagnostics Box
        self.diag_label = QLabel("No document loaded.")
        self.diag_label.setStyleSheet("color: #64748B; font-size: 12px;")
        layout.addWidget(self.diag_label)

        # Strata Controls
        controls_group = QVBoxLayout()
        controls_group.setSpacing(10)

        self.chk_freeze = QCheckBox("Layer A: Freeze Forms & Annotations (Tamper-Proof)")
        self.chk_freeze.setChecked(True)
        controls_group.addWidget(self.chk_freeze)

        self.chk_scrub = QCheckBox("Layer B: Scrub Tracking Metadata & Editing History")
        self.chk_scrub.setChecked(True)
        controls_group.addWidget(self.chk_scrub)

        self.chk_compress = QCheckBox("Layer C: Stream Compression & Object Optimization")
        self.chk_compress.setChecked(True)
        controls_group.addWidget(self.chk_compress)

        self.chk_geopdf = QCheckBox("Spatial Guard: Preserve GeoPDF Coordinate Dictionaries")
        self.chk_geopdf.setChecked(True)
        controls_group.addWidget(self.chk_geopdf)

        layout.addLayout(controls_group)

        # Execute Button
        self.btn_execute = QPushButton("Process & Sanitize PDF")
        self.btn_execute.setObjectName("ActionBtn")
        self.btn_execute.setEnabled(False)
        self.btn_execute.clicked.connect(self.execute_processing)
        layout.addWidget(self.btn_execute)

        # Results Feedback
        self.feedback_label = QLabel("")
        self.feedback_label.setAlignment(Qt.AlignCenter)
        self.feedback_label.setStyleSheet("font-weight: 700; font-size: 13px;")
        layout.addWidget(self.feedback_label)

    def browse_file(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Select PDF File", "", "PDF Files (*.pdf)")
        if file_path:
            self.load_file(file_path)

    def load_file(self, file_path):
        self.selected_file = file_path
        self.engine = StrataEngine(file_path)
        metrics = self.engine.get_document_metrics()
        size_mb = os.path.getsize(file_path) / (1024 * 1024)

        filename = os.path.basename(file_path)
        self.drop_zone.label.setText(f"Loaded: {filename}")
        self.drop_zone.label.setStyleSheet("color: #38BDF8; font-size: 14px; font-weight: 700;")

        diag_text = f"Pages: {metrics['page_count']} | Size: {size_mb:.2f} MB"
        if metrics["has_forms"]:
            diag_text += " | [Forms Detected]"
        if metrics["has_geopdf"]:
            diag_text += " | [GeoPDF Layer Found]"

        self.diag_label.setText(diag_text)
        self.diag_label.setStyleSheet("color: #94A3B8; font-size: 12px;")
        self.btn_execute.setEnabled(True)
        self.feedback_label.setText("")

    def execute_processing(self):
        if not self.selected_file or not self.engine:
            return

        default_out = self.selected_file.rsplit(".", 1)[0] + "_strata.pdf"
        output_path, _ = QFileDialog.getSaveFileName(self, "Save Sanitized PDF", default_out, "PDF Files (*.pdf)")
        if not output_path:
            return

        try:
            results = self.engine.process_strata(
                output_path=output_path,
                freeze_forms=self.chk_freeze.isChecked(),
                scrub_tracking=self.chk_scrub.isChecked(),
                compress_streams=self.chk_compress.isChecked(),
                preserve_geopdf=self.chk_geopdf.isChecked()
            )

            self.feedback_label.setStyleSheet("color: #10B981;")
            self.feedback_label.setText(
                f"Optimized: {results['original_kb']} KB → {results['new_kb']} KB ({results['reduction_pct']}% reduced)"
            )

            QMessageBox.information(
                self, "THT-PDFStrata Complete",
                f"Document Processed Successfully!\n\n"
                f"Original: {results['original_kb']} KB\n"
                f"Sanitized: {results['new_kb']} KB\n"
                f"Reduction: {results['reduction_pct']}%\n\n"
                f"Saved to: {output_path}"
            )

        except Exception as e:
            QMessageBox.critical(self, "Processing Error", f"Failed to execute Strata pipeline:\n{str(e)}")


def main():
    app = QApplication(sys.argv)
    window = PDFStrataWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
