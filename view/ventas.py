import flet as ft

class VentasView(ft.Container):
    def __init__(self, controlador):
        super().__init__()
        self.controlador = controlador

        # 📱 Fondo y configuración (Modo Oscuro Premium)
        self.expand = True
        self.bgcolor = "#0F172A"  # 🔥 Fondo principal oscuro
        self.padding = ft.Padding(left=15, top=10, right=15, bottom=15)

        # ⬅️ Botón volver minimalista
        self.btn_volver = ft.IconButton(
            icon=ft.Icons.ARROW_BACK_IOS_NEW_ROUNDED,
            icon_color="white", # 🔥 Blanco
            icon_size=20,
            tooltip="Regresar",
            on_click=self.controlador.ir_al_menu
        )

        # 🏷️ Título del Carrito
        self.titulo = ft.Text(
            "Carrito",
            size=28,
            weight=ft.FontWeight.BOLD,
            color="white" # 🔥 Principal blanco
        )
        
        self.texto2 = ft.Text(
            "Revisa tu compra",
            size=14,
            weight=ft.FontWeight.W_500,
            color="white54" # 🔥 Gris claro
        )

        # 📜 LISTA CENTRAL SCROLLEABLE
        self.lista_productos = ft.Column(
            scroll=ft.ScrollMode.AUTO,
            expand=True, 
            spacing=10
        )

        # 💰 TEXTO DEL TOTAL
        self.total = ft.Text(
            "$0.00",
            size=24,
            weight=ft.FontWeight.BOLD,
            color="#38BDF8" # 🔥 Total en Cyan eléctrico
        )

        # 🧹 BOTÓN VACIAR CARRITO
        self.btn_reset = ft.OutlinedButton(
            "Vaciar",
            icon=ft.Icons.DELETE_OUTLINE_ROUNDED,
            icon_color="red400",
            style=ft.ButtonStyle(
                color="red400",
                side=ft.BorderSide(1, "red400"), # Borde rojo más brillante para fondo oscuro
                shape=ft.RoundedRectangleBorder(radius=12),
                padding=12
            ),
            on_click=self.reiniciar_venta
        )

        # ✅ BOTÓN PAGAR
        self.btn_finalizar = ft.ElevatedButton(
            "Pagar",
            icon=ft.Icons.CHECK_CIRCLE_ROUNDED,
            color="black", # 🔥 Letras negras para máximo contraste
            bgcolor="#38BDF8", # 🔥 Botón principal en Cyan
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=12),
                padding=12 
            ),
            expand=True, 
            on_click=self.finalizar_compra
        )

        # 💳 PANEL INFERIOR DE PAGO
        self.panel_pago = ft.Container(
            bgcolor="#1E293B", # 🔥 Panel oscuro
            border_radius=20,
            padding=15,
            shadow=ft.BoxShadow(
                spread_radius=0, blur_radius=15, color="black45", offset=ft.Offset(0, -5)
            ),
            content=ft.Column(
                spacing=15,
                controls=[
                    # Fila del Total
                    ft.Row(
                        controls=[
                            ft.Text("Total a cobrar:", size=16, weight=ft.FontWeight.W_600, color="white"),
                            self.total
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER
                    ),
                    # Línea divisoria suave
                    ft.Divider(height=1, color="white24"), # 🔥 Divisor sutil
                    # Fila de botones de acción
                    ft.Row(
                        controls=[self.btn_reset, self.btn_finalizar],
                        spacing=10
                    )
                ]
            )
        )

        # 💎 ENSAMBLAJE FINAL DEL LAYOUT VERTICAL
        self.content = ft.Column(
            controls=[
                ft.Row(controls=[self.btn_volver], alignment=ft.MainAxisAlignment.START),
                ft.Container(height=5),
                ft.Column(controls=[self.titulo, self.texto2], spacing=2),
                ft.Container(height=10),
                self.lista_productos,
                self.panel_pago
            ],
            horizontal_alignment=ft.CrossAxisAlignment.START,
        )

        self.cargar_carrito()

    # =========================
    # CARGAR CARRITO
    # =========================
    def cargar_carrito(self):
        self.lista_productos.controls.clear()

        if not self.controlador.carrito:
             # Mensaje de carrito vacío
             self.lista_productos.controls.append(
                 ft.Container(
                     expand=True,
                     alignment=ft.Alignment.CENTER,
                     content=ft.Column(
                         horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                         alignment=ft.MainAxisAlignment.CENTER, 
                         controls=[
                             ft.Icon(ft.Icons.SHOPPING_BAG_OUTLINED, size=50, color="white24"), # 🔥 Icono sutil
                             ft.Container(height=5),
                             ft.Text("El carrito está vacío", size=16, color="white54", weight=ft.FontWeight.W_500)
                         ]
                     )
                 )
             )
             self.btn_finalizar.disabled = True
             self.btn_reset.disabled = True
        else:
            self.btn_finalizar.disabled = False
            self.btn_reset.disabled = False
            
            for producto in self.controlador.carrito:
                # 🏷️ TARJETA DE PRODUCTO HORIZONTAL
                self.lista_productos.controls.append(
                    ft.Container(
                        bgcolor="#1E293B", # 🔥 Tarjeta oscura
                        border_radius=15,
                        padding=10,
                        shadow=ft.BoxShadow(spread_radius=0, blur_radius=5, color="black26", offset=ft.Offset(0, 2)),
                        content=ft.Row(
                            spacing=15,
                            controls=[
                                # Miniatura de la imagen
                                ft.Container(
                                    bgcolor="#0F172A", # 🔥 Fondo de imagen super oscuro
                                    border_radius=10,
                                    padding=5,
                                    width=60,
                                    height=60,
                                    content=ft.Image(src=producto["imagen"], fit="contain")
                                ),
                                # Info del producto
                                ft.Column(
                                    expand=True, 
                                    spacing=2,
                                    controls=[
                                        ft.Text(producto["nombre"], size=14, weight=ft.FontWeight.BOLD, color="white"),
                                        ft.Text(f"${producto['precio']}", size=13, weight=ft.FontWeight.W_600, color="#38BDF8") # 🔥 Cyan
                                    ]
                                )
                            ],
                            vertical_alignment=ft.CrossAxisAlignment.CENTER
                        )
                    )
                )

        # Actualizar la suma total
        total_sum = sum(p['precio'] for p in self.controlador.carrito)
        self.total.value = f"${total_sum:.2f}"

    # =========================
    def reiniciar_venta(self, e):
        self.controlador.carrito.clear()
        self.cargar_carrito()
        self.update()

    def finalizar_compra(self, e):
        self.controlador.finalizar_compra()