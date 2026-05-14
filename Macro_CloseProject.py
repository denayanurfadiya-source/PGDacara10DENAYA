
"""
macro_dasar.py
QGIS Macro — Langkah 1 dan 2
Nama : Denaya Nur Fadiya
NIM : 25/561063/SV/26508
Acara : 10 — Pemrograman Geospasial Desktop
"""

"""
macro_closeproject.py
QGIS Macro — Versi lengkap dengan ketiga event terisi.
Acara 10 — Pemrograman Geospasial Desktop
"""

NAMA_LAYER = "PEMUKIMAN_AR_25K" # <-- GANTI sesuai layermu
WARNA_ISI = "#85C1E9"
OPACITY = 0.6

def openProject():
    from qgis.core import (
        QgsProject, QgsVectorLayer, QgsMessageLog,
        QgsSymbol, QgsSingleSymbolRenderer, Qgis
    )
    
    from qgis.utils import iface
    from PyQt5.QtGui import QColor
    import datetime
    
    nama_project = QgsProject.instance().title()
    semua_layer = QgsProject.instance().mapLayers()
    
    TAG = "Macro Acara 10"
    
    iface.messageBar().pushMessage(
        "Project Dibuka",
        f"'{nama_project}' — {len(semua_layer)} layer |{datetime.datetime.now().strftime('%H:%M:%S')}",
        level=Qgis.Info, duration=5
    )
    
    # Ringkasan layer ke Log Messages
    QgsMessageLog.logMessage("=" * 40, TAG, Qgis.Info)
    QgsMessageLog.logMessage(f"PROJECT : {nama_project}", TAG, Qgis.Info)
    QgsMessageLog.logMessage(f"DIBUKA : {datetime.datetime.now().strftime('%Y-%m-%d%H:%M:%S')}", TAG, Qgis.Info)
    QgsMessageLog.logMessage("=" * 40, TAG, Qgis.Info)
    for layer in semua_layer.values():
        fitur_info = f" | {layer.featureCount()} fitur" if isinstance(layer,
    QgsVectorLayer) else ""
    
    QgsMessageLog.logMessage(
        f" {layer.name()} [{layer.crs().authid()}]{fitur_info}", TAG, Qgis.Info
    )
    
    # Symbology otomatis
    for layer in semua_layer.values():
        if layer.name().lower() == NAMA_LAYER.lower():
            if not isinstance(layer, QgsVectorLayer):
                break
            simbol = QgsSymbol.defaultSymbol(layer.geometryType())
            simbol.setColor(QColor(WARNA_ISI))
            simbol.setOpacity(OPACITY)
            layer.setRenderer(QgsSingleSymbolRenderer(simbol))
            layer.triggerRepaint()
            iface.layerTreeView().refreshLayerSymbology(layer.id())
            QgsMessageLog.logMessage(
                f"[Macro] Symbology '{layer.name()}' diterapkan.", TAG, Qgis.Info
            )
            break
            
def saveProject():
    from qgis.utils import iface
    from qgis.core import QgsMessageLog, Qgis
    import datetime
    waktu = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    iface.messageBar().pushMessage(
        "Tersimpan", f"Project disimpan pada {waktu}.",
        level=Qgis.Success, duration=3
    )
    print(f"[Macro] Disimpan: {waktu}") # print() aman di saveProject

def closeProject():
    from qgis.core import QgsProject, QgsMessageLog, Qgis
    import datetime
    nama_project = QgsProject.instance().title()
    waktu_tutup = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    TAG = "Macro Acara 10"
    QgsMessageLog.logMessage("=" * 40, TAG, Qgis.Info)
    QgsMessageLog.logMessage(f"PROJECT : {nama_project}", TAG, Qgis.Info)
    QgsMessageLog.logMessage(f"DITUTUP : {waktu_tutup}", TAG, Qgis.Info)
    QgsMessageLog.logMessage("=" * 40, TAG, Qgis.Info)
