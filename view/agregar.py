import flet as ft

class AgregarEditarProductoView(ft.Container):
    def __init__(self, controlador):
        super().__init__()
        self.controlador = controlador

        # 📱 Configuración base de la pantalla (Modo Oscuro)
        self.expand = True
        self.bgcolor = "#0F172A"  # 🔥 Fondo principal oscuro
        self.padding = 20

        es_edicion = controlador.editando_index is not None

        # ⬅️ Botón volver minimalista
        self.btn_volver = ft.IconButton(
            icon=ft.Icons.ARROW_BACK_IOS_NEW_ROUNDED,
            icon_color="white", # 🔥 Blanco para resaltar
            icon_size=20,
            tooltip="Regresar",
            on_click=lambda e: self.controlador.mostrar_inventario()
        )

        # 🏷️ Título Dinámico (Cambia según la acción)
        titulo_texto = "Editar Producto" if es_edicion else "Nuevo Producto"
        subtitulo_texto = "Modifica los datos del artículo" if es_edicion else "Añade un artículo al stock"

        self.titulo = ft.Text(titulo_texto, size=28, weight=ft.FontWeight.BOLD, color="white") # 🔥 Blanco
        self.subtitulo = ft.Text(subtitulo_texto, size=14, weight=ft.FontWeight.W_500, color="white54") # 🔥 Gris claro

        # ✍️ DICCIONARIO DE ESTILOS PARA LOS CAMPOS (Premium Dark)
        estilo_campo = {
            "border_radius": 12,
            "border_color": "white24",
            "focused_border_color": "#38BDF8", 
            "bgcolor": "#0F172A", 
            "color": "white", 
            "cursor_color": "#38BDF8", 
            "label_style": ft.TextStyle(color="white54"), # 🔥 EL FIX AQUÍ: ¡Labels visibles!
            "text_size": 14,
            "height": 55,
            "content_padding": 15
        }

        # 🔤 CAMPOS DE TEXTO CON ICONOS CLAROS
        self.nombre = ft.TextField(
            label="Nombre del producto", 
            prefix=ft.Icon(ft.Icons.LABEL, color="white54"), # 🔥 Icono claro
            **estilo_campo
        )
        
        self.precio = ft.TextField(
            label="Precio", 
            prefix=ft.Icon(ft.Icons.ATTACH_MONEY, color="white54"),
            keyboard_type=ft.KeyboardType.NUMBER,
            **estilo_campo
        )
        
        self.stock = ft.TextField(
            label="Cantidad en Stock", 
            prefix=ft.Icon(ft.Icons.INVENTORY, color="white54"),
            keyboard_type=ft.KeyboardType.NUMBER, 
            **estilo_campo
        )
        
        self.imagen = ft.TextField(
            label="Ruta / URL de la imagen", 
            prefix=ft.Icon(ft.Icons.IMAGE, color="white54"),
            **estilo_campo
        )

        # 🔄 RELLENAR DATOS SI ES EDICIÓN
        if es_edicion:
            p = controlador.productos[controlador.editando_index]
            self.nombre.value = p["nombre"]
            self.precio.value = str(p["precio"])
            self.stock.value = str(p["stock"])
            self.imagen.value = p["imagen"]

        # 💾 BOTÓN GUARDAR
        self.btn_guardar = ft.ElevatedButton(
            "Guardar Cambios" if es_edicion else "Crear Producto",
            icon=ft.Icons.SAVE,
            color="black", # 🔥 Texto negro para máximo contraste
            bgcolor="#38BDF8", # 🔥 Botón full Cyan
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=12),
                padding=15
            ),
            expand=True, 
            on_click=self.guardar
        )

        # 📦 TARJETA CONTENEDORA DEL FORMULARIO
        formulario = ft.Container(
            bgcolor="#1E293B", # 🔥 Fondo de tarjeta gris/azulado oscuro
            border_radius=20,
            padding=20,
            shadow=ft.BoxShadow(
                spread_radius=0, blur_radius=15, color="black45", offset=ft.Offset(0, 5) # Sombra dramática
            ),
            content=ft.Column(
                spacing=15,
                controls=[
                    self.nombre,
                    self.precio,
                    self.stock,
                    self.imagen,
                    ft.Container(height=5),
                    ft.Row(controls=[self.btn_guardar])
                ]
            )
        )

        # 💎 ENSAMBLAJE FINAL DE LA VISTA
        self.content = ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.START,
            scroll=ft.ScrollMode.AUTO, # Por si la pantalla es muy pequeña
            controls=[
                ft.Row(controls=[self.btn_volver]),
                ft.Container(height=5),
                self.titulo,
                self.subtitulo,
                ft.Container(height=15),
                formulario,
                ft.Container(height=20) # Espacio extra abajo
            ]
        )

    def guardar(self, e):
        self.controlador.guardar_producto(
            self.nombre.value,
            self.precio.value,
            self.stock.value,
            self.imagen.value
        )