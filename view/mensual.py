import flet as ft
from datetime import datetime

class ReporteMensualView(ft.Container):
    def __init__(self, controlador):
        super().__init__()
        self.controlador = controlador

        # 📱 Configuración base de la pantalla
        self.expand = True
        self.bgcolor = "#F5F7FA"  
        self.padding = 15

        # Formateamos el mes y año actual de manera elegante (Ej: "Junio 2026")
        mes_actual = datetime.now().strftime("%B %Y").capitalize()

        # ⬅️ Botón volver minimalista y universal
        self.btn_volver = ft.IconButton(
            icon=ft.Icons.ARROW_BACK_IOS, 
            icon_color="blueGrey700",
            icon_size=20,
            tooltip="Regresar",
            on_click=self.controlador.ir_al_menu
        )

        # 🏷️ Encabezado
        self.titulo = ft.Text("Reporte Mensual", size=28, weight=ft.FontWeight.BOLD, color="purple900")
        self.sub = ft.Text(f"Período: {mes_actual}", size=14, weight=ft.FontWeight.W_500, color="blueGrey400")

        # 📜 LISTA DESLIZABLE DE VENTAS
        self.lista_ventas = ft.Column(
            scroll=ft.ScrollMode.AUTO,
            expand=True,
            spacing=10
        )

        # 🧮 CÁLCULO DE VENTAS Y RENDERIZADO
        total_mes = 0

        if not self.controlador.reporte_mes:
            # Estado vacío si no hay ventas registradas en el mes
            self.lista_ventas.controls.append(
                ft.Container(
                    expand=True,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Container(height=50),
                            ft.Icon(ft.Icons.BAR_CHART, size=50, color="blueGrey300"),
                            ft.Container(height=5),
                            ft.Text("Sin ventas registradas este mes", size=16, color="blueGrey400", weight=ft.FontWeight.W_500)
                        ]
                    )
                )
            )
        else:
            for nombre, data in self.controlador.reporte_mes.items():
                total = data["precio"] * data["cantidad"]
                total_mes += total

                # 🏷️ TARJETA POR CADA PRODUCTO VENDIDO (Formato compacto antiderrames)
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
                                # Izquierda: Nombre del producto y volumen vendido
                                ft.Column(
                                    spacing=2,
                                    controls=[
                                        ft.Text(nombre, size=15, weight=ft.FontWeight.BOLD, color="blueGrey900"),
                                        ft.Text(f"{data['cantidad']} unidades acumuladas", size=12, color="blueGrey500")
                                    ]
                                ),
                                # Derecha: Total acumulado monetario
                                ft.Text(f"${total:.2f}", size=16, weight=ft.FontWeight.BOLD, color="purple700")
                            ]
                        )
                    )
                )

        # 💰 GRAN TARJETA DE GANANCIAS MENSUALES (Estilo Banner Completo)
        self.tarjeta_total = ft.Container(
            bgcolor="purple800", # Cambiado a morado premium para hacer juego con el menú
            border_radius=20,
            padding=20,
            width=float("inf"), # 🔥 FIX PERFECTO: Se estira de lado a lado ocupando el ancho completo
            shadow=ft.BoxShadow(spread_radius=0, blur_radius=15, color="purple300", offset=ft.Offset(0, 5)),
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=5,
                controls=[
                    ft.Text("Total Acumulado del Mes", size=14, color="purple200", weight=ft.FontWeight.W_600),
                    ft.Text(f"${total_mes:.2f}", size=36, weight=ft.FontWeight.BOLD, color="white"),
                ]
            )
        )

        # 💎 ENSAMBLAJE FINAL DE LA INTERFAZ
        self.content = ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.START,
            controls=[
                # Botón de regreso
                ft.Row(controls=[self.btn_volver]),
                ft.Container(height=5),
                
                # Títulos principales
                self.titulo,
                self.sub,
                ft.Container(height=15),
                
                # El tarjetón de ingresos expandido
                self.tarjeta_total,
                ft.Container(height=20),
                
                # Subtítulo de desglose
                ft.Text("Resumen de ventas", size=16, weight=ft.FontWeight.BOLD, color="blueGrey800"),
                ft.Container(height=5),

                # Contenedor deslizable de productos
                self.lista_ventas
            ]
        )