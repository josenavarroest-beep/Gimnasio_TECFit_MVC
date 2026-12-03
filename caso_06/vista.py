from pathlib import Path
from PySide6.QtWidgets import QMessageBox, QTableWidgetItem, QHeaderView, QAbstractItemView
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile

CARPETA = Path(__file__).parent


class VistaGimnasio:
    def __init__(self):
        archivo = QFile(str(CARPETA / "ventana_gimnasio.ui"))
        archivo.open(QFile.ReadOnly)
        self.ui = QUiLoader().load(archivo)
        archivo.close()

        ruta_qss = CARPETA / "estilo.qss"
        if ruta_qss.exists():
            with open(ruta_qss, "r", encoding="utf-8") as f:
                self.ui.setStyleSheet(f.read())

        for tabla in (self.ui.tabla_clases, self.ui.tabla_inscripciones):
            tabla.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
            tabla.setEditTriggers(QAbstractItemView.NoEditTriggers)
            tabla.setSelectionBehavior(QAbstractItemView.SelectRows)

    def mostrar_clases(self, clases):
        self.ui.tabla_clases.setRowCount(0)
        for fila, c in enumerate(clases):
            self.ui.tabla_clases.insertRow(fila)
            datos = [str(c.codigo), c.nombre, f"${c.precio:.2f}", str(c.cupos)]
            for col, valor in enumerate(datos):
                self.ui.tabla_clases.setItem(fila, col, QTableWidgetItem(valor))

    def actualizar_combo_clases(self, clases):
        self.ui.cbx_clases.clear()
        for c in clases:
            texto = f"{c.codigo} - {c.nombre} (${c.precio:.2f} | Cupos: {c.cupos})"
            self.ui.cbx_clases.addItem(texto, c.codigo)

    def mostrar_inscripciones(self, inscripciones):
        self.ui.tabla_inscripciones.setRowCount(0)
        for fila, i in enumerate(inscripciones):
            self.ui.tabla_inscripciones.insertRow(fila)
            datos = [
                str(i.numero),
                str(i.codigo_clase),
                str(i.cantidad),
                f"${i.total:.2f}",
                i.fecha,
                i.estado,
            ]
            for col, valor in enumerate(datos):
                self.ui.tabla_inscripciones.setItem(fila, col, QTableWidgetItem(valor))

    def mostrar_reporte(self, total_clases, cupos_libres, activas, anuladas, total_recaudado, clases_llenas):
        llenas_txt = "Ninguna" if len(clases_llenas) == 0 else ", ".join(clases_llenas)
        texto = (
            f"=== REPORTE GENERAL ===\n\n"
            f"• Clases registradas     : {total_clases}\n"
            f"• Cupos libres totales   : {cupos_libres}\n"
            f"• Inscripciones activas  : {activas}\n"
            f"• Inscripciones anuladas : {anuladas}\n"
            f"• Total recaudado        : ${total_recaudado:.2f}\n"
            f"• Clases llenas          : {llenas_txt}"
        )
        self.ui.lbl_reporte.setText(texto)

    def limpiar_form_clase(self):
        self.ui.txt_nombre_clase.clear()
        self.ui.txt_precio_clase.clear()
        self.ui.txt_cupos_clase.clear()

    def mostrar_mensaje(self, mensaje):
        QMessageBox.information(self.ui, "Gimnasio TEC Fit", str(mensaje))

    def mostrar_error(self, error):
        QMessageBox.warning(self.ui, "Error", f"Error: {error}")

    def confirmar_accion(self, pregunta):
        respuesta = QMessageBox.question(
            self.ui,
            "Confirmar acción",
            pregunta,
            QMessageBox.Yes | QMessageBox.No,
        )
        return respuesta == QMessageBox.Yes