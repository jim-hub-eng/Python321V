import tkinter as tk
from tkinter import messagebox, ttk
import json
import os

# ============================================
# ARCHIVO DE DATOS
# ============================================
ARCHIVO_DATOS = "usuarios.json"

# Datos por defecto si no existe el archivo
DATOS_INICIALES = {
    "admin": {"password": "1234", "saldo": 1000.0, "nombre": "Administrador"},
    "juan":  {"password": "5678", "saldo": 500.0,  "nombre": "Juan Pérez"},
    "maria": {"password": "abcd", "saldo": 2500.0, "nombre": "María López"}
}


def cargar_datos():
    """Carga los usuarios desde el archivo JSON."""
    if not os.path.exists(ARCHIVO_DATOS):
        with open(ARCHIVO_DATOS, "w", encoding="utf-8") as f:
            json.dump(DATOS_INICIALES, f, indent=4, ensure_ascii=False)
        return DATOS_INICIALES.copy()
    with open(ARCHIVO_DATOS, "r", encoding="utf-8") as f:
        return json.load(f)


def guardar_datos(datos):
    """Guarda los usuarios en el archivo JSON."""
    with open(ARCHIVO_DATOS, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)


# ============================================
# VENTANA DE LOGIN
# ============================================
class VentanaLogin:
    def __init__(self, root):
        self.root = root
        self.root.title("Banco Bienestar - Iniciar Sesión")
        self.root.geometry("400x350")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e3a5f")

        self.datos = cargar_datos()

        # Título
        tk.Label(
            root, text="BANCO BIENESTAR",
            font=("Arial", 20, "bold"),
            bg="#1e3a5f", fg="white"
        ).pack(pady=30)

        # Frame de formulario
        frame = tk.Frame(root, bg="#1e3a5f")
        frame.pack(pady=10)

        tk.Label(
            frame, text="Usuario:",
            font=("Arial", 11), bg="#1e3a5f", fg="white"
        ).grid(row=0, column=0, sticky="w", pady=5)

        self.entry_usuario = tk.Entry(frame, font=("Arial", 11), width=22)
        self.entry_usuario.grid(row=0, column=1, pady=5, padx=10)

        tk.Label(
            frame, text="Contraseña:",
            font=("Arial", 11), bg="#1e3a5f", fg="white"
        ).grid(row=1, column=0, sticky="w", pady=5)

        self.entry_password = tk.Entry(frame, font=("Arial", 11), width=22, show="*")
        self.entry_password.grid(row=1, column=1, pady=5, padx=10)

        # Botón login
        tk.Button(
            root, text="Iniciar Sesión",
            font=("Arial", 12, "bold"),
            bg="#2ecc71", fg="white",
            width=20, cursor="hand2",
            command=self.iniciar_sesion
        ).pack(pady=25)

        # Enter para iniciar sesión
        self.root.bind("<Return>", lambda e: self.iniciar_sesion())

        self.entry_usuario.focus()

    def iniciar_sesion(self):
        usuario = self.entry_usuario.get().strip().lower()
        password = self.entry_password.get().strip()

        if not usuario or not password:
            messagebox.showwarning("Campos vacíos", "Por favor complete todos los campos.")
            return

        if usuario in self.datos and self.datos[usuario]["password"] == password:
            messagebox.showinfo("Bienvenido", f"¡Hola, {self.datos[usuario]['nombre']}!")
            self.root.destroy()
            abrir_ventana_banco(usuario)
        else:
            messagebox.showerror("Error", "Usuario o contraseña incorrectos.")
            self.entry_password.delete(0, tk.END)


# ============================================
# VENTANA PRINCIPAL DEL BANCO
# ============================================
class VentanaBanco:
    def __init__(self, usuario):
        self.usuario = usuario
        self.datos = cargar_datos()

        self.root = tk.Tk()
        self.root.title(f"🏦 Banco Bienestar - {self.datos[usuario]['nombre']}")
        self.root.geometry("500x450")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f4f8")

        self.crear_widgets()

    def crear_widgets(self):
        # Encabezado
        header = tk.Frame(self.root, bg="#1e3a5f", height=80)
        header.pack(fill="x")

        tk.Label(
            header, text=f"Bienvenido, {self.datos[self.usuario]['nombre']}",
            font=("Arial", 15, "bold"),
            bg="#1e3a5f", fg="white"
        ).pack(pady=10)

        tk.Label(
            header, text=f"Usuario: {self.usuario}",
            font=("Arial", 10),
            bg="#1e3a5f", fg="#cbd5e1"
        ).pack()

        # Saldo actual
        self.lbl_saldo = tk.Label(
            self.root,
            text=f"💰 Saldo disponible: ${self.datos[self.usuario]['saldo']:,.2f}",
            font=("Arial", 16, "bold"),
            bg="#f0f4f8", fg="#27ae60"
        )
        self.lbl_saldo.pack(pady=25)

        # Frame de botones
        frame_botones = tk.Frame(self.root, bg="#f0f4f8")
        frame_botones.pack(pady=10)

        estilo_btn = {
            "font": ("Arial", 11, "bold"),
            "width": 18, "height": 2,
            "cursor": "hand2", "fg": "white", "bd": 0
        }

        tk.Button(
            frame_botones, text="Depositar",
            bg="#3498db", command=self.depositar, **estilo_btn
        ).grid(row=0, column=0, padx=10, pady=10)

        tk.Button(
            frame_botones, text="Retirar",
            bg="#e67e22", command=self.retirar, **estilo_btn
        ).grid(row=0, column=1, padx=10, pady=10)

        tk.Button(
            frame_botones, text="Consultar Saldo",
            bg="#9b59b6", command=self.consultar, **estilo_btn
        ).grid(row=1, column=0, padx=10, pady=10)

        tk.Button(
            frame_botones, text="Cerrar Sesión",
            bg="#e74c3c", command=self.cerrar_sesion, **estilo_btn
        ).grid(row=1, column=1, padx=10, pady=10)

        # Historial simple
        tk.Label(
            self.root, text="Últimas operaciones:",
            font=("Arial", 10, "bold"),
            bg="#f0f4f8", fg="#34495e"
        ).pack(pady=(20, 5))

        self.lista_historial = tk.Listbox(
            self.root, height=5, width=55,
            font=("Arial", 9), bg="white", fg="#2c3e50"
        )
        self.lista_historial.pack(pady=5)

    # ---------- Operaciones ----------
    def actualizar_saldo(self):
        self.lbl_saldo.config(
            text=f"💰 Saldo disponible: ${self.datos[self.usuario]['saldo']:,.2f}"
        )

    def depositar(self):
        monto = self.pedir_monto("Depositar", "Ingrese el monto a depositar:")
        if monto is None:
            return
        self.datos[self.usuario]["saldo"] += monto
        guardar_datos(self.datos)
        self.actualizar_saldo()
        self.lista_historial.insert(
            tk.END, f"➕ Depósito: +${monto:,.2f}"
        )
        messagebox.showinfo("Depósito exitoso",
                            f"Se depositaron ${monto:,.2f} correctamente.")

    def retirar(self):
        monto = self.pedir_monto("Retirar", "Ingrese el monto a retirar:")
        if monto is None:
            return
        if monto > self.datos[self.usuario]["saldo"]:
            messagebox.showerror("Fondos insuficientes",
                                 "No tiene saldo suficiente para este retiro.")
            return
        self.datos[self.usuario]["saldo"] -= monto
        guardar_datos(self.datos)
        self.actualizar_saldo()
        self.lista_historial.insert(
            tk.END, f"➖ Retiro: -${monto:,.2f}"
        )
        messagebox.showinfo("Retiro exitoso",
                            f"Se retiraron ${monto:,.2f} correctamente.")

    def consultar(self):
        saldo = self.datos[self.usuario]["saldo"]
        messagebox.showinfo(
            "Consulta de saldo",
            f"👤 Usuario: {self.usuario}\n"
            f"🧾 Nombre: {self.datos[self.usuario]['nombre']}\n"
            f"💰 Saldo actual: ${saldo:,.2f}"
        )

    def pedir_monto(self, titulo, mensaje):
        """Ventana emergente para pedir un monto. Retorna float o None."""
        ventana = tk.Toplevel(self.root)
        ventana.title(titulo)
        ventana.geometry("320x160")
        ventana.resizable(False, False)
        ventana.configure(bg="#f0f4f8")
        ventana.transient(self.root)
        ventana.grab_set()

        tk.Label(
            ventana, text=mensaje,
            font=("Arial", 11), bg="#f0f4f8"
        ).pack(pady=15)

        entry = tk.Entry(ventana, font=("Arial", 12), width=20)
        entry.pack(pady=5)
        entry.focus()

        resultado = {"valor": None}

        def confirmar():
            texto = entry.get().strip()
            try:
                monto = float(texto)
                if monto <= 0:
                    messagebox.showerror("Error", "El monto debe ser mayor a 0.", parent=ventana)
                    return
                resultado["valor"] = monto
                ventana.destroy()
            except ValueError:
                messagebox.showerror("Error", "Ingrese un número válido.", parent=ventana)

        entry.bind("<Return>", lambda e: confirmar())

        tk.Button(
            ventana, text="Confirmar",
            bg="#2ecc71", fg="white",
            font=("Arial", 10, "bold"), width=15,
            cursor="hand2", command=confirmar
        ).pack(pady=10)

        self.root.wait_window(ventana)
        return resultado["valor"]

    def cerrar_sesion(self):
        if messagebox.askyesno("Cerrar sesión", "¿Desea cerrar sesión?"):
            self.root.destroy()
            iniciar_aplicacion()


# ============================================
# INICIO DE LA APLICACIÓN
# ============================================
def abrir_ventana_banco(usuario):
    app = VentanaBanco(usuario)
    app.root.mainloop()


def iniciar_aplicacion():
    root = tk.Tk()
    VentanaLogin(root)
    root.mainloop()


if __name__ == "__main__":
    iniciar_aplicacion()