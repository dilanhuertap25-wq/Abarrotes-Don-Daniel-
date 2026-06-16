import flet as ft

class LoginView(ft.Container):
    def __init__(self, controlador):
        super().__init__()
        self.controlador = controlador

        # 📱 Fondo RADICAL centrado
        self.expand = True
        self.bgcolor = "#0F172A" 
        self.padding = 30
        self.alignment = ft.Alignment.CENTER  

        # 🔤 Campos de Texto Estilizados Modo Oscuro
        self.txt_usuario = ft.TextField(
            label="Usuario",
            prefix_icon=ft.Icons.PERSON,
            border_radius=12,
            border_color="white10", 
            focused_border_color="#38BDF8", 
            bgcolor="#1E293B", 
            color="white", 
            label_style=ft.TextStyle(color="white54"),
            height=55,
        )

        self.txt_password = ft.TextField(
            label="Contraseña",
            prefix_icon=ft.Icons.LOCK,
            password=True,               
            can_reveal_password=True,    
            border_radius=12,
            border_color="white10",
            focused_border_color="#38BDF8",
            bgcolor="#1E293B",
            color="white",
            label_style=ft.TextStyle(color="white54"),
            height=55,
        )

        # 🚀 Botón Ingresar (Corregido con el "color raro")
        self.btn_ingresar = ft.ElevatedButton(
            "Iniciar Sesión",
            icon=ft.Icons.LOGIN,
            icon_color="#38BDF8", # 🔥 Toque cyan para el candadito
            color="white",
            bgcolor="#1E293B", # 🔥 El mismo color de las tarjetas
            width=280,                  
            height=55,                  
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=15),
                elevation=8,
                shadow_color="black54"
            ),
            on_click=self.ejecutar_login
        )

        # ⬅️ Botón regresar
        self.btn_regresar = ft.TextButton(
            "Volver a la portada",
            icon=ft.Icons.ARROW_BACK,
            style=ft.ButtonStyle(color="white54"), 
            on_click=lambda e: self.controlador.mostrar_bienvenida()
        )

        # 💎 Contenedor de la interfaz
        self.content = ft.Column(
            controls=[
                # Icono con fondo de cristal similar al menú
                ft.Container(
                    content=ft.Icon(ft.Icons.LOCK, size=40, color="#38BDF8"),
                    bgcolor="white10",
                    padding=15,
                    border_radius=25,
                ),
                ft.Container(height=5),
                ft.Text("Acceso Administrativo", size=24, weight=ft.FontWeight.BOLD, color="white"),
                ft.Text("Por favor introduce tus credenciales", size=13, color="white54"),
                
                ft.Container(height=15),
                
                self.txt_usuario,
                self.txt_password,
                
                ft.Container(height=20),
                
                self.btn_ingresar,
                self.btn_regresar
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
        )

    def ejecutar_login(self, e):
        user = self.txt_usuario.value.strip()
        pasw = self.txt_password.value.strip()

        acceso_concedido = self.controlador.verificar_login(user, pasw)

        if not acceso_concedido:
            self.page.snack_bar = ft.SnackBar(
                content=ft.Text("Usuario o contraseña incorrectos", color="white"),
                bgcolor="red", 
                duration=2000
            )
            self.page.snack_bar.open = True
            self.page.update()