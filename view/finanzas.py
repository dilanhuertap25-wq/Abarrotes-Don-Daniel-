import flet as ft
from datetime import datetime

class FinanzasView(ft.Container):
    def __init__(self, controlador):
        super().__init__()
        self.controlador = controlador

        # 📱 Fondo oscuro premium
        self.expand = True
        self.bgcolor = "#0F172A"  
        self.padding = 15

        fecha_actual = datetime.now().strftime("%d/%m/%Y")
        mes_actual = datetime.now().strftime("%B %Y").capitalize()

        # ⬅️ Botón volver
        self.btn_volver = ft.IconButton(
            icon=ft.Icons.ARROW_BACK_IOS_NEW_ROUNDED, 
            icon_color="white70",
            icon_size=20,
            tooltip="Regresar",
            on_click=self.controlador.ir_al_menu
        )

        # ==========================================
        # 1️⃣ LÓGICA Y DISEÑO: REPORTE DEL DÍA
        # ==========================================
        self.lista_ventas_dia = ft.Column(scroll=ft.ScrollMode.AUTO, expand=True, spacing=10)
        total_dia = 0

        if not self.controlador.reporte_dia:
            self.lista_ventas_dia.controls.append(
                self._crear_estado_vacio(ft.Icons.INSERT_CHART_OUTLINED, "Aún no hay ventas hoy")
            )
        else:
            for nombre, data in self.controlador.reporte_dia.items():
                total = data["precio"] * data["cantidad"]
                total_dia += total
                self.lista_ventas_dia.controls.append(self._crear_tarjeta_producto(nombre, data, total, "unidades"))

        tarjeta_total_dia = self._crear_tarjeta_gran_total("Ingresos de Hoy", total_dia, "#0284C7", "#0369A1", "cyan400")
        
        contenido_dia = ft.Column([
            ft.Text(f"Fecha: {fecha_actual}", size=14, color="white54"),
            ft.Container(height=5),
            tarjeta_total_dia,
            ft.Container(height=10),
            ft.Text("Desglose del día", size=16, weight=ft.FontWeight.BOLD, color="white"),
            self.lista_ventas_dia
        ])

        # ==========================================
        # 2️⃣ LÓGICA Y DISEÑO: REPORTE MENSUAL
        # ==========================================
        self.lista_ventas_mes = ft.Column(scroll=ft.ScrollMode.AUTO, expand=True, spacing=10)
        total_mes = 0

        if not self.controlador.reporte_mes:
            self.lista_ventas_mes.controls.append(
                self._crear_estado_vacio(ft.Icons.BAR_CHART, "Sin ventas registradas este mes")
            )
        else:
            for nombre, data in self.controlador.reporte_mes.items():
                total = data["precio"] * data["cantidad"]
                total_mes += total
                self.lista_ventas_mes.controls.append(self._crear_tarjeta_producto(nombre, data, total, "acumuladas"))

        tarjeta_total_mes = self._crear_tarjeta_gran_total("Acumulado del Mes", total_mes, "#7E22CE", "#6B21A8", "purple300")

        contenido_mes = ft.Column([
            ft.Text(f"Período: {mes_actual}", size=14, color="white54"),
            ft.Container(height=5),
            tarjeta_total_mes,
            ft.Container(height=10),
            ft.Text("Resumen global", size=16, weight=ft.FontWeight.BOLD, color="white"),
            self.lista_ventas_mes
        ])

        # ==========================================
        # 🗂️ TABS CUSTOM (100% ANTI-ERRORES)
        # ==========================================
        # Este es el contenedor que va a cambiar de "Día" a "Mes" dinámicamente
        self.vista_actual = ft.Container(
            content=contenido_dia, 
            expand=True, 
            padding=ft.Padding(0, 15, 0, 0)
        )

        # 🔄 Funciones para cambiar de pestaña y estilo de botones
        def cambiar_a_dia(e):
            self.vista_actual.content = contenido_dia
            self.btn_dia.bgcolor = "#38BDF8"  # Cyan encendido
            self.btn_dia.color = "black"
            self.btn_mes.bgcolor = "#1E293B"  # Oscuro apagado
            self.btn_mes.color = "white54"
            self.update()

        def cambiar_a_mes(e):
            self.vista_actual.content = contenido_mes
            self.btn_mes.bgcolor = "#38BDF8"  # Cyan encendido
            self.btn_mes.color = "black"
            self.btn_dia.bgcolor = "#1E293B"  # Oscuro apagado
            self.btn_dia.color = "white54"
            self.update()

        # 🎛️ Botones que actuarán como nuestras pestañas
        self.btn_dia = ft.ElevatedButton(
            "Hoy", 
            icon=ft.Icons.TODAY_ROUNDED, 
            bgcolor="#38BDF8", 
            color="black", # Empieza seleccionado
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10)),
            on_click=cambiar_a_dia
        )
        
        self.btn_mes = ft.ElevatedButton(
            "Este Mes", 
            icon=ft.Icons.ASSESSMENT_ROUNDED, 
            bgcolor="#1E293B", 
            color="white54", # Empieza inactivo
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10)),
            on_click=cambiar_a_mes
        )

        # 💎 ENSAMBLAJE FINAL
        self.content = ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.START,
            expand=True,
            controls=[
                # Header
                ft.Row(controls=[self.btn_volver]),
                ft.Text("Finanzas", size=30, weight=ft.FontWeight.BOLD, color="white"),
                ft.Container(height=5),
                
                # Botones "Tabs" centrados
                ft.Row([self.btn_dia, self.btn_mes], alignment=ft.MainAxisAlignment.CENTER),
                
                # El contenedor que inyecta la vista seleccionada
                self.vista_actual
            ]
        ) 

    # 🛠️ FUNCIONES DE DISEÑO REUTILIZABLES (Para no repetir código)
    def _crear_estado_vacio(self, icono, texto):
        return ft.Container(
            expand=True, alignment=ft.Alignment.CENTER,
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Container(height=50),
                    ft.Icon(icono, size=50, color="white24"),
                    ft.Text(texto, size=16, color="white54", weight=ft.FontWeight.W_500)
                ]
            )
        )

    def _crear_tarjeta_producto(self, nombre, data, total, texto_cantidad):
        return ft.Container(
            bgcolor="#1E293B", border_radius=12, padding=15,
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Column(
                        spacing=2,
                        controls=[
                            ft.Text(nombre, size=15, weight=ft.FontWeight.BOLD, color="white"),
                            ft.Text(f"{data['cantidad']} {texto_cantidad} a ${data['precio']} c/u", size=12, color="white54")
                        ]
                    ),
                    ft.Text(f"${total:.2f}", size=16, weight=ft.FontWeight.BOLD, color="#38BDF8")
                ]
            )
        )

    def _crear_tarjeta_gran_total(self, titulo, total, bgcolor, shadowcolor, textcolor):
        return ft.Container(
            bgcolor=bgcolor, border_radius=20, padding=20, width=float("inf"),
            shadow=ft.BoxShadow(spread_radius=0, blur_radius=15, color=shadowcolor, offset=ft.Offset(0, 5)),
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=5,
                controls=[
                    ft.Text(titulo, size=14, color="white70", weight=ft.FontWeight.W_600),
                    ft.Text(f"${total:.2f}", size=36, weight=ft.FontWeight.BOLD, color="white"),
                ]
            )
        )