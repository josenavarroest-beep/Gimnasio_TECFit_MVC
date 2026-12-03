class ControladorGimnasio:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

        self.vista.ui.btn_registrar_clase.clicked.connect(self.registrar_clase)
        self.vista.ui.btn_limpiar_clase.clicked.connect(self.vista.limpiar_form_clase)
        self.vista.ui.btn_buscar_clase.clicked.connect(self.buscar_clase)
        self.vista.ui.btn_mostrar_todas.clicked.connect(self.refrescar_todo)

        self.vista.ui.btn_inscribir.clicked.connect(self.inscribir_socio)
        self.vista.ui.btn_anular.clicked.connect(self.anular_inscripcion)
        self.vista.ui.btn_reporte.clicked.connect(self.actualizar_reporte)

        self.refrescar_todo()

    def refrescar_todo(self):
        self.vista.ui.txt_buscar_clase.clear()
        self.vista.mostrar_clases(self.modelo.clases)
        self.vista.actualizar_combo_clases(self.modelo.clases)
        self.vista.mostrar_inscripciones(self.modelo.inscripciones)
        self.actualizar_reporte()

    def registrar_clase(self):
        try:
            nombre = self.vista.ui.txt_nombre_clase.text()
            precio_txt = self.vista.ui.txt_precio_clase.text().strip()
            cupos_txt = self.vista.ui.txt_cupos_clase.text().strip()

            if precio_txt == "" or cupos_txt == "":
                raise ValueError("precio y cupos son obligatorios.")

            precio = float(precio_txt)
            cupos = int(cupos_txt)

            clase = self.modelo.registrar(nombre, precio, cupos)
            self.modelo.guardar()
            self.vista.limpiar_form_clase()
            self.refrescar_todo()
            self.vista.mostrar_mensaje(
                f"Clase '{clase.nombre}' registrada con código {clase.codigo}."
            )
        except ValueError as error:
            self.vista.mostrar_error(error)

    def buscar_clase(self):
        nombre = self.vista.ui.txt_buscar_clase.text()
        resultados = self.modelo.buscar(nombre)
        self.vista.mostrar_clases(resultados)

    def inscribir_socio(self):
        try:
            codigo_clase = self.vista.ui.cbx_clases.currentData()
            if codigo_clase is None:
                raise ValueError("seleccione una clase válida.")

            cantidad_txt = self.vista.ui.txt_cantidad.text().strip()
            if cantidad_txt == "":
                raise ValueError("ingrese la cantidad de cupos.")

            cantidad = int(cantidad_txt)
            inscripcion, clase = self.modelo.inscribir(codigo_clase, cantidad)
            self.modelo.guardar()
            self.vista.ui.txt_cantidad.clear()
            self.refrescar_todo()
            self.vista.mostrar_mensaje(
                f"Inscripción N.º {inscripcion.numero} registrada. Total: ${inscripcion.total:.2f}. Quedan {clase.cupos} cupos."
            )
        except ValueError as error:
            self.vista.mostrar_error(error)

    def anular_inscripcion(self):
        fila = self.vista.ui.tabla_inscripciones.currentRow()
        if fila < 0:
            self.vista.mostrar_error("seleccione una inscripción en la tabla para anular.")
            return

        numero = int(self.vista.ui.tabla_inscripciones.item(fila, 0).text())
        if not self.vista.confirmar_accion(f"¿Desea anular la inscripción N.º {numero}?"):
            return

        try:
            inscripcion, clase = self.modelo.anular(numero)
            self.modelo.guardar()
            self.refrescar_todo()
            self.vista.mostrar_mensaje(
                f"Se anula y vuelven {inscripcion.cantidad} cupos al código {clase.codigo}."
            )
        except ValueError as error:
            self.vista.mostrar_error(error)

    def actualizar_reporte(self):
        datos = self.modelo.reporte()
        self.vista.mostrar_reporte(*datos)