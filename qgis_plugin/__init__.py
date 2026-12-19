"""
THT-PDFStrata QGIS Plugin Integration Hook.
Developed by Terra Hydro Technologies (Ravens Vue LLC).
"""

from qgis.PyQt.QtWidgets import QAction
from qgis.PyQt.QtGui import QIcon


class PDFStrataQGISPlugin:
    def __init__(self, iface):
        self.iface = iface
        self.action = None

    def initGui(self):
        """Adds THT-PDFStrata action to the QGIS Plugin menu and Toolbar."""
        self.action = QAction("Export Layout with THT-PDFStrata", self.iface.mainWindow())
        self.action.setStatusTip("Sanitize, compress, and guard GeoPDF spatial coordinates")
        self.action.triggered.connect(self.run)

        # Add to Menu and Toolbar
        self.iface.addPluginToMenu("&THT-PDFStrata", self.action)
        self.iface.addToolBarIcon(self.action)

    def unload(self):
        """Removes actions when plugin is disabled in QGIS."""
        if self.action:
            self.iface.removePluginMenu("&THT-PDFStrata", self.action)
            self.iface.removeToolBarIcon(self.action)

    def run(self):
        """Executes the Strata layout export workflow."""
        try:
            from pdfstrata.qgis_exporter import run_from_qgis_console
            run_from_qgis_console()
        except Exception as e:
            self.iface.messageBar().pushCritical("THT-PDFStrata Error", f"Failed to execute export: {str(e)}")


def classFactory(iface):
    """QGIS plugin loader entrypoint."""
    return PDFStrataQGISPlugin(iface)
