import flet as ft

class MenuView(ft.Container): 
    def __init__(self, controlador):
        super().__init__()
        self.controlador = controlador

        # 📱 Fondo RADICAL: Modo oscuro premium (Azul medianoche profundo)
        self.expand = True
        self.bgcolor = "#0F172A" 
        self.padding = ft.Padding(left=20, top=20, right=20, bottom=20)

        # ⬅️ Botón volver minimalista (blanco para que resalte)
        self.btn_volver = ft.IconButton(
            icon=ft.Icons.ARROW_BACK_IOS_NEW_ROUNDED,
            icon_color="white70",
            icon_size=20,
            tooltip="Regresar",
            on_click=self.controlador.mostrar_bienvenida
        )

        # 🏷️ Títulos del encabezado adaptados al fondo oscuro
        self.titulo = ft.Text(
            "Panel de Administrador",
            size=30,
            weight=ft.FontWeight.BOLD,
            color="white"
        )

        self.texto2 = ft.Text(
            "¿Qué deseas gestionar hoy?", 
            size=15, 
            weight=ft.FontWeight.W_500,
            color="white54"
        )

        # 🛠️ FUNCIÓN POO INTERNA: Nueva estructura tipo "Banner" horizontal
        def crear_fila_menu(titulo, subtitulo, icono, color_icono, funcion_click):
            return ft.Container(
                content=ft.Row(
                    controls=[
                        # 1. Círculo del icono con fondo translúcido
                        ft.Container(
                            content=ft.Icon(icono, color=color_icono, size=28),
                            bgcolor="white10", # Transparencia sutil
                            width=55,
                            height=55,
                            border_radius=18,
                            alignment=ft.Alignment.CENTER
                        ),
                        # 2. Textos centrales (el expand=True empuja la flecha a la derecha)
                        ft.Column(
                            controls=[
                                ft.Text(titulo, size=16, weight=ft.FontWeight.BOLD, color="white"),
                                ft.Text(subtitulo, size=13, color="white54"),
                            ],
                            spacing=2,
                            expand=True 
                        ),
                        # 3. Flecha indicadora de navegación
                        ft.Icon(ft.Icons.ARROW_FORWARD_IOS_ROUNDED, color="white24", size=18)
                    ],
                    alignment=ft.MainAxisAlignment.START,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                padding=15,
                bgcolor="#1E293B", # Tarjeta un poco más clara que el fondo
                border_radius=20,
                on_click=funcion_click, 
                shadow=ft.BoxShadow(
                    spread_radius=0,
                    blur_radius=15,
                    color="black26", 
                    offset=ft.Offset(0, 6)
                )
            )

        # 🎛️ Inicializamos las opciones
        self.card_inventario = crear_fila_menu(
            "Inventario", "Revisar stock y productos", ft.Icons.INVENTORY_2_ROUNDED, "cyan400", self.controlador.mostrar_inventario
        )
        
        self.card_finanzas = crear_fila_menu(
            "Finanzas y Reportes", "Métricas del día y mes", ft.Icons.QUERY_STATS_ROUNDED, "amber400", self.controlador.mostrar_finanzas
        )

        # 🧱 Lista vertical
        botones_lista = ft.Column(
            controls=[
                self.card_inventario,
                self.card_finanzas
            ],
            spacing=15
        )

        # 💎 Contenido final estructurado verticalmente
        self.content = ft.Column(
            controls=[
                ft.Row(
                    controls=[self.btn_volver],
                    alignment=ft.MainAxisAlignment.START
                ),
                ft.Container(height=5),
                
                ft.Column(
                    controls=[
                        self.titulo,
                        self.texto2,
                    ],
                    spacing=4,
                    horizontal_alignment=ft.CrossAxisAlignment.START
                ),
                ft.Container(height=25), 
                
                botones_lista
            ],
            horizontal_alignment=ft.CrossAxisAlignment.START,
            alignment=ft.MainAxisAlignment.START,
        )