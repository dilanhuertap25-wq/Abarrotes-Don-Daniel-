import flet as ft
from view.bienvenida import BienvenidaView
from view.login import LoginView # 🔥 NUEVA VISTA
from view.menu import MenuView
from view.inventario import InventarioView
from view.ventas import VentasView
from view.dia import ReporteDiaView
from view.mensual import ReporteMensualView
from view.agregar import AgregarEditarProductoView
from view.finanzas import FinanzasView


class MainController:
    def __init__(self, page: ft.Page):
        self.page = page
        self.page.title = "App POO con MVC"

        # 🔥 RESOLUCIÓN DE CELULAR
        self.page.window.width = 380   
        self.page.window.height = 760  
        self.page.window.resizable = False 
        self.page.window.center() 

        # 🔒 CREDENCIALES ÚNICAS DEL ADMINISTRADOR
        self.usuario_admin = "admin"
        self.password_admin = "1234"

        self.carrito = []
        self.reporte_dia = {}
        self.reporte_mes = {}
        self.editando_index = None

        self.productos = [
            {"nombre": "Sabritas", "precio": 10, "imagen": "sabritas.png", "stock": 5},
            {"nombre": "Coca-cola", "precio": 10, "imagen": "coca.png", "stock": 5},
            {"nombre": "Galletas", "precio": 10, "imagen": "galletas.png", "stock": 5},
            {"nombre": "Agua", "precio": 10, "imagen": "agua.png", "stock": 5},
            {"nombre": "Pepsi", "precio": 10, "imagen": "pepsi.png", "stock": 5},
            {"nombre": "Doritos", "precio": 10, "imagen": "doritos.png", "stock": 5},
        ]

        self.mostrar_bienvenida()

    def __getitem__(self, key):
        return getattr(self, key)

    # =========================
    # VISTAS Y NAVEGACIÓN
    # =========================
    def mostrar_bienvenida(self):
        self.page.controls.clear()
        self.page.add(BienvenidaView(self))
        self.page.update()

    def mostrar_login(self, e=None):
        """🔥 Te lleva a la nueva pantalla de inicio de sesión"""
        self.page.controls.clear()
        self.page.add(LoginView(self))
        self.page.update()

    def verificar_login(self, usuario, contrasenia):
        """🔐 Valida las credenciales del administrador"""
        if usuario == self.usuario_admin and contrasenia == self.password_admin:
            self.ir_al_menu()
            return True
        return False

    def ir_al_menu(self, e=None):
        self.page.controls.clear()
        self.page.add(MenuView(self))
        self.page.update()

    def mostrar_inventario(self, e=None):
        self.page.controls.clear()
        self.page.add(InventarioView(self))
        self.page.update()

    def mostrar_ventas(self, e=None):
        self.page.controls.clear()
        self.page.add(VentasView(self))
        self.page.update()

    def mostrar_finanzas(self, e=None):
        self.page.controls.clear()
        self.page.add(FinanzasView(self))
        self.page.update()

    def mostrar_reportedia(self, e=None):
        self.page.controls.clear()
        self.page.add(ReporteDiaView(self))
        self.page.update()

    def mostrar_reportemensual(self, e=None):
        self.page.controls.clear()
        self.page.add(ReporteMensualView(self))
        self.page.update()

    def mostrar_agregar_producto(self, e=None):
        self.editando_index = None
        self.page.controls.clear()
        self.page.add(AgregarEditarProductoView(self))
        self.page.update()

    def editar_producto(self, index):
        self.editando_index = index
        self.page.controls.clear()
        self.page.add(AgregarEditarProductoView(self))
        self.page.update()

    # =========================
    # CRUD PRODUCTOS
    # =========================
    def guardar_producto(self, nombre, precio, stock, imagen):
        nuevo = {
            "nombre": nombre,
            "precio": float(precio) if precio else 0,
            "stock": int(stock) if stock else 0,
            "imagen": imagen if imagen else "default.png"
        }

        if self.editando_index is None:
            self.productos.append(nuevo)
        else:
            self.productos[self.editando_index] = nuevo

        self.editando_index = None
        self.mostrar_inventario()

    def eliminar_producto(self, index):
        self.productos.pop(index)
        self.mostrar_inventario()

    # =========================
    # VENTAS
    # =========================
    def agregar_a_venta(self, producto):
        if producto["stock"] > 0:
            self.carrito.append(producto)
            self.mostrar_ventas()

    def finalizar_compra(self):
        conteo = {}

        for p in self.carrito:
            nombre = p["nombre"]
            conteo[nombre] = conteo.get(nombre, 0) + 1

        for producto in self.productos:
            nombre = producto["nombre"]

            if nombre in conteo:
                cantidad = conteo[nombre]

                producto["stock"] -= cantidad
                if producto["stock"] < 0:
                    producto["stock"] = 0

                # DIA
                if nombre not in self.reporte_dia:
                    self.reporte_dia[nombre] = {"precio": producto["precio"], "cantidad": 0}
                self.reporte_dia[nombre]["cantidad"] += cantidad

                # MES
                if nombre not in self.reporte_mes:
                    self.reporte_mes[nombre] = {"precio": producto["precio"], "cantidad": 0}
                self.reporte_mes[nombre]["cantidad"] += cantidad

        self.carrito.clear()
        self.mostrar_inventario()