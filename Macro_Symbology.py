
"""
macro_dasar.py
QGIS Macro — Langkah 1 dan 2
Nama : Denaya Nur Fadiya
NIM : 25/561063/SV/26508
Acara : 10 — Pemrograman Geospasial Desktop
"""

"""
macro_symbology.py
QGIS Macro — Otomasi symbology layer saat project dibuka.
Acara 10 — Pemrograman Geospasial Desktop
"""

# ================================================================
# KONFIGURASI — BAGIAN INI WAJIB DIUBAH OLEH MAHASISWA
# ================================================================
NAMA_LAYER = "ADMINISTRASIDESA_AR_25K" # <-- GANTI dengan nama layer poligonmu
WARNA_ISI = "#85C1E9" # kode hex warna isi — boleh diubah
OPACITY = 0.6 # transparansi: 0.0 (bening) – 1.0 (penuh)
# ================================================================
def openProject():
    from qgis.core import (
        QgsProject, QgsVectorLayer, QgsMessageLog,
        QgsSymbol, QgsSingleSymbolRenderer, Qgis
    )
    
    from qgis.utils import iface
    from PyQt5.QtGui import QColor
    
    for layer in QgsProject.instance().mapLayers().values():
        if layer.name().lower() == NAMA_LAYER.lower():
            # Pastikan layer yang ditemukan adalah layer vektor
            
            if not isinstance(layer, QgsVectorLayer):
                print(f"[Macro] '{NAMA_LAYER}' bukan layer vektor.")
                return
            
            # Buat simbol baru sesuai tipe geometri layer
            simbol = QgsSymbol.defaultSymbol(layer.geometryType())
            simbol.setColor(QColor(WARNA_ISI))
            simbol.setOpacity(OPACITY)
            
            # Terapkan renderer ke layer dan perbarui tampilan
            layer.setRenderer(QgsSingleSymbolRenderer(simbol))
            layer.triggerRepaint()
            iface.layerTreeView().refreshLayerSymbology(layer.id())
            
            QgsMessageLog.logMessage(
                f"[Macro] Symbology '{layer.name()}' diterapkan: {WARNA_ISI}",
                "Macro Acara 10", Qgis.Info
            )
            return # hentikan loop setelah layer ditemukan 
            
    QgsMessageLog.logMessage(
        f"[Macro] Layer '{NAMA_LAYER}' tidak ditemukan di project.",
        "Macro Acara 10", Qgis.Warning
    )
       
def saveProject():
    from qgis.utils import iface
    from qgis.core import Qgis
    iface.messageBar().pushMessage(
        "Tersimpan",
        "Project berhasil disimpan.",
        level=Qgis.Success,
        duration=3
    )
def closeProject():
    pass