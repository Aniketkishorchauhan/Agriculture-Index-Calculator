import os
from qgis.PyQt.QtWidgets import QAction
from qgis.PyQt.QtGui     import QIcon
from qgis.PyQt.QtCore    import QSize


class AgriIndexPlugin:
    def __init__(self, iface):
        self.iface   = iface
        self.dialog  = None
        self.action  = None
        self.plugin_dir = os.path.dirname(__file__)

    def initGui(self):
        # Load icon from plugin folder
        icon_path = os.path.join(self.plugin_dir, "icon.png")
        icon = QIcon(icon_path)

        self.action = QAction(icon, "Agriculture Index Calculator", self.iface.mainWindow())
        self.action.setToolTip(
            "Agriculture Index Calculator\n"
            "Calculate NDVI, EVI, NDWI and 49 more indices\n"
            "from Sentinel-2 or Landsat imagery in one click"
        )
        self.action.setWhatsThis(
            "Opens the Agriculture Index Calculator plugin. "
            "Supports Sentinel-2 and Landsat 8/9. "
            "Calculates 52 spectral indices including NDVI, EVI, NDWI, BSI, LAI and more."
        )
        self.action.setStatusTip("Calculate spectral indices from satellite imagery")
        self.action.triggered.connect(self.run)

        # Add to Raster menu and toolbar
        self.iface.addToolBarIcon(self.action)
        self.iface.addPluginToRasterMenu("&Agriculture Index Calculator", self.action)

    def unload(self):
        self.iface.removePluginRasterMenu("&Agriculture Index Calculator", self.action)
        self.iface.removeToolBarIcon(self.action)
        if self.dialog:
            self.dialog.close()
            self.dialog = None

    def run(self):
        from .dialog import MainDialog
        if self.dialog is None:
            self.dialog = MainDialog(self.iface)
        self.dialog.show()
        self.dialog.raise_()
        self.dialog.activateWindow()
