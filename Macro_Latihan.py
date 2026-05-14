"""
macro_latihan.py
QGIS Macro — Latihan Mandiri Acara 11

Nama : Denaya Nur Fadiya
NIM : 25/561063/SV/26508
Tanggal : 07/05/2026
"""

# ================================================================
# KONFIGURASI — WAJIB DIISI SESUAI DATA MILIKMU
# ================================================================

NAMA_LAYER = "ADMINISTRASIDESA_AR_25K"      # TODO: ganti dengan nama layer poligonmu
WARNA_ISI = "#FF0099" # TODO: pilih warna hex (contoh: #F9E79F)
OPACITY = 0.8 # TODO: ubah jika perlu (0.0 – 1.0)

# ================================================================


def openProject():
    from qgis.core import (
        QgsProject,
        QgsVectorLayer,
        QgsMessageLog,
        QgsSymbol,
        QgsSingleSymbolRenderer,
        Qgis
    )

    from qgis.utils import iface
    from PyQt5.QtGui import QColor

    import datetime

    nama_project = QgsProject.instance().title()
    waktu_buka = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    semua_layer = QgsProject.instance().mapLayers()

    TAG = "Macro Acara 10"

    # TODO 1: Tampilkan message bar berisi nama_project dan waktu_buka
    iface.messageBar().pushMessage(
        "Layer telah dibuka",  # judul
        f"'{nama_project}' — {len(semua_layer)} layer |{datetime.datetime.now().strftime('%H:%M:%S')}",
        level=Qgis.Info, duration=5,  # isi pesan
    )

    # TODO 2: Catat nama dan CRS semua layer ke Log Messages
    QgsMessageLog.logMessage("=" * 40, TAG, Qgis.Info)

    for layer in semua_layer.values():
        QgsMessageLog.logMessage(
            f" {layer.name()} [{layer.crs().authid()}]", TAG, Qgis.Info
        )

    QgsMessageLog.logMessage("=" * 40, TAG, Qgis.Info)

    # TODO 3: Ubah symbology layer NAMA_LAYER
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

            # TODO 4: cetak konfirmasi
            QgsMessageLog.logMessage(
                f"[Macro] Symbology '{layer.name()}' diterapkan.", TAG, Qgis.Info
            )

            break


def saveProject():
    # TODO 5: message bar sukses + print() log waktu simpan ke Console
    pass


def closeProject():
    # TODO 6: catat nama project dan waktu ke Log Messages (QgsMessageLog)
    pass