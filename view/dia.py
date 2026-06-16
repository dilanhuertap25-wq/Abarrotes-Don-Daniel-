import flet as ft
from datetime import datetime

class ReporteDiaView(ft.Container):
    def __init__(self, controlador):
        super().__init__()
        self.controlador = controlador

        # 📱 Configuración base de la pantalla
        self.expand = True
        self.bgcolor = "#F5F7FA"  
        self.padding = 15

        fecha_actual = datetime.now().strftime("%d/%m/%Y")

        # ⬅️ Botón volver minimalista
        self.btn_volver = ft.IconButton(
            icon=ft.Icons.ARROW_BACK_IOS, 
            icon_color="blueGrey700",
            icon_size=20,
            tooltip="Regresar",
            on_click=self.controlador.ir_al_menu
        )

        # 🏷️ Encabezado
        self.titulo = ft.Text("Reporte del Día", size=28, weight=ft.FontWeight.BOLD, color="blue900")
        self.fecha = ft.Text(f"Fecha: {fecha_actual}", size=14, weight=ft.FontWeight.W_500, color="blueGrey400")

        # 📜 LISTA DESLIZABLE DE VENTAS
        self.lista_ventas = ft.Column(
            scroll=ft.ScrollMode.AUTO,
            expand=True,
            spacing=10
        )

        # 🧮 CÁLCULO DE VENTAS Y RENDERIZADO DE LA LISTA
        total_dia = 0

        if not self.controlador.reporte_dia:
            # Estado vacío si no hay ventas
            self.lista_ventas.controls.append(
                ft.Container(
                    expand=True,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Container(height=50),
                            ft.Icon(ft.Icons.INSERT_CHART_OUTLINED, size=50, color="blueGrey300"),
                            ft.Container(height=5),
                            ft.Text("Aún no hay ventas hoy", size=16, color="blueGrey400", weight=ft.FontWeight.W_500)
                        ]
                    )
                )
            )
        else:
            for nombre, data in self.controlador.reporte_dia.items():
                total = data["precio"] * data["cantidad"]
                total_dia += total

                # 🏷️ TARJETA POR CADA PRODUCTO VENDIDO
                self.lista_ventas.controls.append(
                    ft.Container(
                        bgcolor="white",
                        border_radius=12,
                        padding=15,
                        shadow=ft.BoxShadow(spread_radius=0, blur_radius=5, color="black12", offset=ft.Offset(0, 2)),
                        content=ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                # Izquierda: Nombre, Cantidad y Precio Unitario
                                ft.Column(
                                    spacing=2,
                                    controls=[
                                        ft.Text(nombre, size=15, weight=ft.FontWeight.BOLD, color="blueGrey900"),
                                        ft.Text(f"{data['cantidad']} unidades a ${data['precio']} c/u", size=12, color="blueGrey500")
                                    ]
                                ),
                                # Derecha: Subtotal de ese producto
                                ft.Text(f"${total:.2f}", size=16, weight=ft.FontWeight.BOLD, color="green700")
                            ]
                        )
                    )
                )

        # 💰 GRAN TARJETA DE GANANCIAS TOTALES (Dashboard Style)
        self.tarjeta_total = ft.Container(
            bgcolor="blue800",
            border_radius=20,
            padding=20,
            width=float("inf"), # 🔥 FIX: Esto la obliga a estirarse de lado a lado
            shadow=ft.BoxShadow(spread_radius=0, blur_radius=15, color="blue400", offset=ft.Offset(0, 5)),
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=5,
                controls=[
                    ft.Text("Ingresos Totales", size=14, color="blue200", weight=ft.FontWeight.W_600),
                    ft.Text(f"${total_dia:.2f}", size=36, weight=ft.FontWeight.BOLD, color="white"),
                ]
            )
        )

        # 💎 ENSAMBLAJE FINAL
        self.content = ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.START,
            controls=[
                # Header
                ft.Row(controls=[self.btn_volver]),
                ft.Container(height=5),
                self.titulo,
                self.fecha,
                ft.Container(height=15),
                
                # Tarjeta de Ganancias
                self.tarjeta_total,
                ft.Container(height=20),
                
                # Subtítulo de la lista
                ft.Text("Desglose de productos", size=16, weight=ft.FontWeight.BOLD, color="blueGrey800"),
                ft.Container(height=5),

                # Lista de ventas scrolleable
                self.lista_ventas
            ]
        )