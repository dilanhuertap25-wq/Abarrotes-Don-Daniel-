import flet as ft

class BienvenidaView(ft.Container):
    def __init__(self, controlador):
        super().__init__()
        self.controlador = controlador

        # 📱 Fondo RADICAL: Modo oscuro premium
        self.expand = True
        self.bgcolor = "#0F172A"  
        self.padding = 30
        self.alignment = ft.Alignment.CENTER

        # 🐻 Contenedor premium para el logo
        self.logo_premium = ft.Container(
            content=ft.Image(
                src="osito.jpg",
                fit="cover",  
            ),
            width=140,
            height=140,
            border_radius=35,  
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,  
            shadow=ft.BoxShadow(
                spread_radius=2,
                blur_radius=20,
                color="black45",  
                offset=ft.Offset(0, 10),
            )
        )
        
        # 🏷️ Título principal adaptado al dark mode
        self.texto_bienvenida1 = ft.Text(
            "Abarrotes\nDon Daniel",
            size=34,
            weight=ft.FontWeight.BOLD,
            color="white", 
            text_align=ft.TextAlign.CENTER,
        )

        # ✉️ Subtítulo elegante con transparencia
        self.texto_bienvenida2 = ft.Text(
            "¡Bienvenido de nuevo!",
            size=18,
            weight=ft.FontWeight.W_500,
            color="white54", 
            text_align=ft.TextAlign.CENTER
        )
        
        # 🚀 Botón llamativo (Corregido con el "color raro" del menú)
        self.boton_inicio = ft.ElevatedButton(
            "Ingresar al Sistema", 
            icon=ft.Icons.ARROW_FORWARD_ROUNDED,
            icon_color="#38BDF8", # 🔥 Toque cyan para que resalte
            on_click=self.controlador.mostrar_login, 
            width=280,
            height=55,  
            bgcolor="#1E293B", # 🔥 El color exacto de las tarjetas del menú
            color="white",
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=15),  
                elevation=8, 
                shadow_color="black54"
            )
        )

        # 🛠️ Ensamblamos
        self.content = ft.Column(
            controls=[
                self.logo_premium,
                ft.Container(height=15),  
                self.texto_bienvenida1,
                self.texto_bienvenida2,
                ft.Container(height=60),  
                self.boton_inicio
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
        )