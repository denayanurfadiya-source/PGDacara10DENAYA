
"""
macro_dasar.py
QGIS Macro — Langkah 1 dan 2
Nama : Denaya Nur Fadiya
NIM : 25/561063/SV/26508
Acara : 10 — Pemrograman Geospasial Desktop
"""
def openProject():
    from qgis.core import QgsProject, Qgis
    from qgis.utils import iface
    
    nama_project = QgsProject.instance().title()
    jumlah_layer = len(QgsProject.instance().mapLayers())
    
    iface.messageBar().pushMessage(
        "Project Dibuka",
        f"'{nama_project}' memiliki {jumlah_layer} layer",
        level=Qgis.Info,
        duration=5
    )

def saveProject():
    pass

def closeProject():
    pass
    

"""
macro_dasar.py
QGIS Macro — Langkah 1 dan 2
Nama : Denaya Nur Fadiya
NIM : 25/561063/SV/26508
Acara : 10 — Pemrograman Geospasial Desktop
"""
def openProject():
    from qgis.core import QgsProject, QgsVectorLayer, QgsMessageLog, Qgis
    from qgis.utils import iface
    import datetime
    
    nama_project = QgsProject.instance().title()
    semua_layer = QgsProject.instance().mapLayers()
    TAG = "Macro Acara 10" # nama tab di Log Messages
    
    # Pesan message bar (seperti Langkah 1)
    iface.messageBar().pushMessage(
        "Project Dibuka",
        f"'{nama_project}' memiliki {len(semua_layer)} layer",
        level=Qgis.Info,
        duration=5
    )
    
    # Ringkasan ke Log Messages — bisa dibaca kapan saja
    QgsMessageLog.logMessage("=" * 40, TAG, Qgis.Info)
    QgsMessageLog.logMessage(f"PROJECT : {nama_project}", TAG, Qgis.Info)
    QgsMessageLog.logMessage(
        f"DIBUKA : {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        TAG, Qgis.Info
    )
    QgsMessageLog.logMessage(f"LAYER : {len(semua_layer)}", TAG, Qgis.Info)
    QgsMessageLog.logMessage("=" * 40, TAG, Qgis.Info)
    
    for layer in semua_layer.values():
        info = f" {layer.name()} | {layer.crs().authid()}"
        if isinstance(layer, QgsVectorLayer):
            info += f" | {layer.featureCount()} fitur"
        else:
            info += " | (raster)"
        QgsMessageLog.logMessage(info, TAG, Qgis.Info)
        
def saveProject():
    pass
    
def closeProject():
    pass
