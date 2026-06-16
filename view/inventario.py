import flet as ft

class InventarioView(ft.Container): 
    def __init__(self, controlador):
        super().__init__()
        self.controlador = controlador

        # 📱 Configuración de pantalla (Modo Oscuro Premium)
        self.expand = True
        self.bgcolor = "#0F172A"  # 🔥 Fondo principal oscuro
        self.padding = ft.Padding(left=15, top=10, right=15, bottom=15)

        # ⬅️ Botón volver minimalista
        self.btn_volver = ft.IconButton(
            icon=ft.Icons.ARROW_BACK_IOS_NEW_ROUNDED,
            icon_color="white", # 🔥 Blanco para resaltar
            icon_size=20,
            tooltip="Regresar",
            on_click=self.controlador.ir_al_menu
        )

        # 🏷️ Encabezados limpios
        self.titulo = ft.Text(
            "Inventario",
            size=28,
            weight=ft.FontWeight.BOLD,
            color="white" # 🔥 Texto principal en blanco
        )

        self.texto2 = ft.Text(
            "Control de Stock actual",
            size=14,
            weight=ft.FontWeight.W_500,
            color="white54" # 🔥 Subtítulo en gris claro
        )

        # 🎛️ GRID: 2 columnas con proporción rectangular estilizada
        self.grid = ft.GridView(
            expand=True,
            runs_count=2,        
            spacing=12,
            run_spacing=12,
            child_aspect_ratio=0.7, 
        )

        # =========================
        # 📦 RENDERIZADO DE PRODUCTOS
        # =========================
        for i, producto in enumerate(self.controlador["productos"]):

            sin_stock = producto["stock"] <= 0

            self.grid.controls.append(
                ft.Container(
                    bgcolor="#1E293B", # 🔥 Color de tarjeta oscuro
                    border_radius=18,
                    padding=10,
                    shadow=ft.BoxShadow(
                        spread_radius=0,
                        blur_radius=8,
                        color="black45", # Sombra más oscura
                        offset=ft.Offset(0, 4)
                    ),
                    content=ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.START, 
                        spacing=4,
                        controls=[
                            
                            # 1. Contenedor de la Imagen
                            ft.Container(
                                content=ft.Image(
                                    src=producto["imagen"],
                                    fit="contain",
                                ),
                                bgcolor="#0F172A", # 🔥 Fondo de imagen haciendo contraste
                                border_radius=12,
                                height=90,
                                width=160,
                                alignment=ft.Alignment.CENTER,
                            ),
                            
                            # 2. Nombre del Producto
                            ft.Text(
                                producto["nombre"],
                                size=13,
                                weight=ft.FontWeight.BOLD,
                                color="white", # 🔥 Nombre en blanco
                                max_lines=1,
                                overflow="ellipsis" 
                            ),
                            
                            # 3. Estado del Stock
                            ft.Text(
                                f"Stock: {producto['stock']}" if not sin_stock else "Agotado",
                                size=11,
                                weight=ft.FontWeight.W_600,
                                color="green400" if not sin_stock else "red400" # Colores más brillantes para fondo oscuro
                            ),
                            
                            ft.Container(expand=True),
                            
                            # 4. Fila de Precio y Acciones
                            ft.Row(
                                controls=[
                                    ft.Text(
                                        f"${producto['precio']}",
                                        size=15,
                                        weight=ft.FontWeight.BOLD,
                                        color="#38BDF8" # 🔥 Precio en Cyan eléctrico
                                    ),
                                    # Caja de herramientas del producto
                                    ft.Row(
                                        controls=[
                                            # Editar
                                            ft.IconButton(
                                                icon=ft.Icons.EDIT_ROUNDED,
                                                icon_color="white54",
                                                icon_size=16,
                                                width=24,
                                                height=24,
                                                padding=0,
                                                on_click=lambda e, index=i: self.controlador.editar_producto(index)
                                            ),
                                            # Eliminar
                                            ft.IconButton(
                                                icon=ft.Icons.DELETE_OUTLINED,
                                                icon_color="red400",
                                                icon_size=16,
                                                width=24,
                                                height=24,
                                                padding=0,
                                                on_click=lambda e, index=i: self.controlador.eliminar_producto(index)
                                            ),
                                            # Agregar
                                            ft.IconButton(
                                                icon=ft.Icons.ADD_ROUNDED,
                                                icon_color="black" if not sin_stock else "white54", # Icono negro para contraste con cyan
                                                bgcolor="#38BDF8" if not sin_stock else "#0F172A", # 🔥 Botón Cyan
                                                icon_size=14,
                                                width=26,
                                                height=26,
                                                padding=0, 
                                                disabled=sin_stock,
                                                on_click=lambda e, p=producto: self.controlador.agregar_a_venta(p)
                                            )
                                        ],
                                        spacing=1,
                                        vertical_alignment=ft.CrossAxisAlignment.CENTER 
                                    )
                                ],
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER 
                            )
                        ]
                    )
                )
            )

        # =========================
        # ➕ TARJETA AGREGAR PRODUCTO
        # =========================
        self.grid.controls.append(
            ft.Container(
                bgcolor="#1E293B", # 🔥 Tarjeta oscura
                border_radius=18,
                alignment=ft.Alignment.CENTER,
                on_click=self.controlador.mostrar_agregar_producto,
                shadow=ft.BoxShadow(
                    spread_radius=0, blur_radius=8, color="black45", offset=ft.Offset(0, 4)
                ),
                content=ft.Column(
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Container(
                            content=ft.Icon(ft.Icons.ADD_ROUNDED, color="#38BDF8", size=28), # 🔥 Cyan
                            bgcolor="#0F172A", # 🔥 Fondo interno super oscuro
                            width=50,
                            height=50,
                            border_radius=14,
                            alignment=ft.Alignment.CENTER
                        ),
                        ft.Container(height=2),
                        ft.Text(
                            "Nuevo Producto",
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color="#38BDF8" # 🔥 Cyan
                        )
                    ]
                )
            )
        )

        # =========================
        # 💎 ENSAMBLAJE FINAL DEL LAYOUT
        # =========================
        self.content = ft.Column(
            controls=[
                ft.Row(
                    controls=[self.btn_volver],
                    alignment=ft.MainAxisAlignment.START
                ),
                ft.Container(height=5),
                ft.Column(
                    controls=[self.titulo, self.texto2],
                    spacing=2,
                ),
                ft.Container(height=15),
                ft.Container(
                    expand=True,
                    content=self.grid
                )
            ],
            horizontal_alignment=ft.CrossAxisAlignment.START,
            alignment=ft.MainAxisAlignment.START,
        )