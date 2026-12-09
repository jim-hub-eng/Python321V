# 🏦 Banco Bienestar — Aplicación de Escritorio con Tkinter

Aplicación de escritorio desarrollada en **Python** usando **Tkinter** que simula
un sistema bancario básico. Permite a los usuarios **iniciar sesión**,
**depositar**, **retirar** y **consultar su saldo**. Los datos se guardan de
forma persistente en un archivo `usuarios.json`.

---

## 📋 Tabla de Contenidos

- [Características](#-características)
- [Requisitos](#-requisitos)
- [Instalación y ejecución](#-instalación-y-ejecución)
- [Credenciales de prueba](#-credenciales-de-prueba)
- [Estructura del proyecto](#-estructura-del-proyecto)
- [Explicación detallada del código](#-explicación-detallada-del-código)
  - [1. Importaciones](#1-importaciones)
  - [2. Configuración del archivo de datos](#2-configuración-del-archivo-de-datos)
  - [3. Funciones de persistencia](#3-funciones-de-persistencia)
  - [4. Clase `VentanaLogin`](#4-clase-ventanalogin)
  - [5. Clase `VentanaBanco`](#5-clase-ventanabanco)
  - [6. Funciones de arranque](#6-funciones-de-arranque)
- [Flujo de la aplicación](#-flujo-de-la-aplicación)
- [Formato de `usuarios.json`](#-formato-de-usuariosjson)
- [Posibles mejoras](#-posibles-mejoras)

---

## ✨ Características

- 🔐 **Login** con validación de usuario y contraseña.
- 💵 **Depositar** dinero con validación de montos.
- 💸 **Retirar** dinero con verificación de fondos suficientes.
- 📊 **Consultar** el saldo actual del usuario.
- 💾 **Persistencia** de datos en un archivo JSON.
- 📜 **Historial** de operaciones visible en pantalla.
- 🚪 **Cerrar sesión** que regresa a la pantalla de login.

---

## 🧰 Requisitos

- Python **3.8 o superior**.
- `tkinter` (incluido por defecto en la instalación estándar de Python).

> En Linux, si `tkinter` no está instalado, ejecutar:
> ```bash
> sudo apt install python3-tk
> ```

---

## 🚀 Instalación y ejecución

1. Clona el repositorio o descarga el archivo `main.py`.
2. Abre una terminal en la carpeta del proyecto.
3. Ejecuta:

```bash
python main.py
```

> La primera vez que se ejecute, se creará automáticamente el archivo
> `usuarios.json` con los usuarios de prueba.

---

## 🔑 Credenciales de prueba

| Usuario | Contraseña | Saldo inicial |
|---------|-----------|----------------|
| `admin` | `1234`    | $1,000.00      |
| `juan`  | `5678`    | $500.00        |
| `maria` | `abcd`    | $2,500.00      |

---

## 📁 Estructura del proyecto

```
banco-bienestar/
│
├── main.py           # Código principal de la aplicación
├── usuarios.json     # Base de datos local (se genera automáticamente)
└── README.md         # Este archivo
```

---

## 🔍 Explicación detallada del código

### 1. Importaciones

```python
import tkinter as tk
from tkinter import messagebox, ttk
import json
import os
```

| Módulo | Uso |
|--------|-----|
| `tkinter` (`tk`) | Construcción de la interfaz gráfica (ventanas, botones, etiquetas). |
| `messagebox` | Cuadros de diálogo (avisos, errores, confirmaciones). |
| `ttk` | Widgets con estilo (aunque no se usa directamente aquí, se deja disponible). |
| `json` | Serialización y lectura del archivo de datos. |
| `os` | Verificación de la existencia del archivo `usuarios.json`. |

---

### 2. Configuración del archivo de datos

```python
ARCHIVO_DATOS = "usuarios.json"

DATOS_INICIALES = {
    "admin": {"password": "1234", "saldo": 1000.0, "nombre": "Administrador"},
    "juan":  {"password": "5678", "saldo": 500.0,  "nombre": "Juan Pérez"},
    "maria": {"password": "abcd", "saldo": 2500.0, "nombre": "María López"}
}
```

- **`ARCHIVO_DATOS`**: nombre del archivo JSON donde se persisten los usuarios.
- **`DATOS_INICIALES`**: diccionario con los usuarios que se usarán como "semilla"
  la primera vez que se ejecute el programa.

Cada usuario tiene tres campos:
- `password`: contraseña en texto plano (⚠️ para producción debería encriptarse).
- `saldo`: dinero disponible (`float`).
- `nombre`: nombre real mostrado en la interfaz.

---

### 3. Funciones de persistencia

```python
def cargar_datos():
    if not os.path.exists(ARCHIVO_DATOS):
        with open(ARCHIVO_DATOS, "w", encoding="utf-8") as f:
            json.dump(DATOS_INICIALES, f, indent=4, ensure_ascii=False)
        return DATOS_INICIALES.copy()
    with open(ARCHIVO_DATOS, "r", encoding="utf-8") as f:
        return json.load(f)
```

**Qué hace:**
1. Si `usuarios.json` **no existe**, lo crea con los datos iniciales.
2. Retorna una **copia** de `DATOS_INICIALES` (con `.copy()`) para evitar
   modificar el diccionario original por referencia.
3. Si ya existe, lo **lee** con `json.load()` y devuelve el diccionario.

**Parámetros clave:**
- `encoding="utf-8"`: asegura el soporte de caracteres especiales (tildes, ñ).
- `indent=4`: formatea el JSON para que sea legible al abrirlo manualmente.
- `ensure_ascii=False`: permite guardar caracteres Unicode directamente
  (necesario para `"Juan Pérez"` o `"María López"`).

```python
def guardar_datos(datos):
    with open(ARCHIVO_DATOS, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)
```

**Qué hace:** sobrescribe el archivo JSON con el diccionario completo recibido.

---

### 4. Clase `VentanaLogin`

#### `__init__(self, root)`

```python
def __init__(self, root):
    self.root = root
    self.root.title("Banco Bienestar - Iniciar Sesión")
    self.root.geometry("400x350")
    self.root.resizable(False, False)
    self.root.configure(bg="#1e3a5f")
    self.datos = cargar_datos()
```

**Qué hace:**
- Recibe la ventana raíz (`root`) creada en `iniciar_aplicacion()`.
- Configura:
  - **título**: `"Banco Bienestar - Iniciar Sesión"`.
  - **tamaño fijo**: `400x350` píxeles, no redimensionable.
  - **color de fondo**: azul oscuro `#1e3a5f`.
- Carga los usuarios desde `usuarios.json` en `self.datos`.

**Widgets creados:**

| Widget | Descripción |
|--------|-------------|
| `tk.Label` (título) | Muestra el nombre "BANCO BIENESTAR" en grande y blanco. |
| `tk.Frame` (formulario) | Contenedor para agrupar etiquetas y campos. |
| `tk.Entry` (usuario) | Campo de texto para el usuario. |
| `tk.Entry` (contraseña) | Campo de texto con `show="*"` para ocultar caracteres. |
| `tk.Button` | Botón "Iniciar Sesión" que dispara `iniciar_sesion()`. |

Además, se vincula la tecla **Enter** al método `iniciar_sesion`:

```python
self.root.bind("<Return>", lambda e: self.iniciar_sesion())
```

Y se da foco automático al campo usuario con `self.entry_usuario.focus()`.

---

#### `iniciar_sesion(self)`

```python
def iniciar_sesion(self):
    usuario = self.entry_usuario.get().strip().lower()
    password = self.entry_password.get().strip()
```

- Toma los valores de los campos.
- `.strip()` **quita espacios en blanco** al inicio y final.
- `.lower()` **normaliza a minúsculas** el usuario (evita errores por mayúsculas).

```python
    if not usuario or not password:
        messagebox.showwarning("Campos vacíos", "Por favor complete todos los campos.")
        return
```

- **Validación básica**: no permite continuar si algún campo está vacío.

```python
    if usuario in self.datos and self.datos[usuario]["password"] == password:
        messagebox.showinfo("Bienvenido", f"¡Hola, {self.datos[usuario]['nombre']}!")
        self.root.destroy()
        abrir_ventana_banco(usuario)
    else:
        messagebox.showerror("Error", "Usuario o contraseña incorrectos.")
        self.entry_password.delete(0, tk.END)
```

- **Verifica** que el usuario exista **y** que la contraseña coincida.
- Si es correcto:
  1. Muestra mensaje de bienvenida con el nombre real.
  2. **Destruye** la ventana de login (`self.root.destroy()`).
  3. Abre la ventana principal del banco (`abrir_ventana_banco`).
- Si falla: muestra error y **limpia el campo contraseña**.

---

### 5. Clase `VentanaBanco`

#### `__init__(self, usuario)`

```python
def __init__(self, usuario):
    self.usuario = usuario
    self.datos = cargar_datos()
    self.root = tk.Tk()
    ...
```

- Recibe el **nombre del usuario que inició sesión**.
- **Vuelve a cargar** los datos desde el JSON (garantiza datos frescos).
- **Crea una nueva ventana** principal `tk.Tk()` (porque la anterior fue destruida).
- Configura título dinámico con el nombre real y tamaño `500x450`.

#### `crear_widgets(self)`

Construye toda la interfaz:

**a) Encabezado (`header`)**
- `Frame` azul con dos etiquetas:
  - Bienvenida personalizada: `"Bienvenido, {nombre}"`.
  - Nombre de usuario en gris claro.

**b) Etiqueta de saldo (`self.lbl_saldo`)**
- Se guarda como atributo porque **se actualizará** cada vez que cambie el saldo.
- Formato monetario: `f"${saldo:,.2f}"` → ejemplo: `$1,000.00`.

**c) Frame de botones**

Usa un diccionario `estilo_btn` para reutilizar estilos:

```python
estilo_btn = {
    "font": ("Arial", 11, "bold"),
    "width": 18, "height": 2,
    "cursor": "hand2", "fg": "white", "bd": 0
}
```

Los botones se ubican en una cuadrícula 2x2 con `.grid()`:

| Fila | Columna 0 | Columna 1 |
|------|-----------|-----------|
| 0 | 💵 Depositar | 💸 Retirar |
| 1 | 📊 Consultar | 🚪 Cerrar Sesión |

Cada botón está vinculado a su método:
- `command=self.depositar`
- `command=self.retirar`
- `command=self.consultar`
- `command=self.cerrar_sesion`

**d) Historial (`self.lista_historial`)**
- `Listbox` de 5 filas donde se agregan las operaciones recientes.
- Se usa `self.lista_historial.insert(tk.END, "...")` para añadir.

---

#### `actualizar_saldo(self)`

```python
def actualizar_saldo(self):
    self.lbl_saldo.config(
        text=f"💰 Saldo disponible: ${self.datos[self.usuario]['saldo']:,.2f}"
    )
```

**Qué hace:** reconfigura el texto de la etiqueta de saldo tras una operación.
Se llama después de cada depósito o retiro.

---

#### `depositar(self)`

```python
def depositar(self):
    monto = self.pedir_monto("Depositar", "Ingrese el monto a depositar:")
    if monto is None:
        return
    self.datos[self.usuario]["saldo"] += monto
    guardar_datos(self.datos)
    self.actualizar_saldo()
    self.lista_historial.insert(tk.END, f"➕ Depósito: +${monto:,.2f}")
    messagebox.showinfo("Depósito exitoso", f"Se depositaron ${monto:,.2f} correctamente.")
```

**Flujo:**
1. Abre ventana emergente para pedir monto (`pedir_monto`).
2. Si el usuario cancela o hay error → retorna (`None`).
3. Suma el monto al saldo del usuario.
4. **Persiste** los cambios con `guardar_datos`.
5. Actualiza la etiqueta de saldo.
6. Agrega la operación al historial.
7. Muestra confirmación.

---

#### `retirar(self)`

```python
def retirar(self):
    monto = self.pedir_monto("Retirar", "Ingrese el monto a retirar:")
    if monto is None:
        return
    if monto > self.datos[self.usuario]["saldo"]:
        messagebox.showerror("Fondos insuficientes", "No tiene saldo suficiente para este retiro.")
        return
    self.datos[self.usuario]["saldo"] -= monto
    guardar_datos(self.datos)
    self.actualizar_saldo()
    self.lista_historial.insert(tk.END, f"➖ Retiro: -${monto:,.2f}")
    messagebox.showinfo("Retiro exitoso", f"Se retiraron ${monto:,.2f} correctamente.")
```

**Diferencia clave con `depositar`:**
- **Valida** que el monto **no supere el saldo disponible**.
- Si no hay fondos suficientes → muestra error y **detiene la operación**.
- Si todo bien → resta el monto, guarda, actualiza e informa.

---

#### `consultar(self)`

```python
def consultar(self):
    saldo = self.datos[self.usuario]["saldo"]
    messagebox.showinfo(
        "Consulta de saldo",
        f"👤 Usuario: {self.usuario}\n"
        f"🧾 Nombre: {self.datos[self.usuario]['nombre']}\n"
        f"💰 Saldo actual: ${saldo:,.2f}"
    )
```

**Qué hace:** muestra un `messagebox` con:
- Nombre de usuario.
- Nombre real.
- Saldo actual formateado.

---

#### `pedir_monto(self, titulo, mensaje)`

Método auxiliar **reutilizable** para solicitar un monto al usuario.

```python
def pedir_monto(self, titulo, mensaje):
    ventana = tk.Toplevel(self.root)
    ventana.title(titulo)
    ventana.geometry("320x160")
    ventana.resizable(False, False)
    ventana.configure(bg="#f0f4f8")
    ventana.transient(self.root)
    ventana.grab_set()
```

**Detalles importantes:**
- `tk.Toplevel`: crea una **ventana secundaria** (hija de la principal).
- `transient(self.root)`: la mantiene **al frente** de la ventana principal.
- `grab_set()`: hace la ventana **modal** (bloquea la interacción con la ventana padre
  hasta que se cierre).

```python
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
```

**¿Por qué usar un diccionario `resultado`?**
Porque en Python las variables locales no pueden reasignarse desde una función
anidada sin `nonlocal`. Almacenar en un diccionario permite **compartir el valor**
entre `confirmar()` y `pedir_monto()` sin recurrir a `nonlocal`.

**Validaciones:**
- `float(texto)` → intenta convertir a número.
  - Si falla (`ValueError`) → error "Ingrese un número válido".
- Si `monto <= 0` → error "El monto debe ser mayor a 0".
- `parent=ventana` en los `messagebox` asegura que los errores **aparezcan
  encima** de la ventana modal.

```python
    entry.bind("<Return>", lambda e: confirmar())
    ...
    self.root.wait_window(ventana)
    return resultado["valor"]
```

- **Enter** también confirma la operación.
- `self.root.wait_window(ventana)`: **bloquea** la ejecución hasta que la ventana
  sea destruida. Después retorna el valor almacenado.

---

#### `cerrar_sesion(self)`

```python
def cerrar_sesion(self):
    if messagebox.askyesno("Cerrar sesión", "¿Desea cerrar sesión?"):
        self.root.destroy()
        iniciar_aplicacion()
```

**Qué hace:**
1. Pide confirmación con `askyesno` (sí/no).
2. Si el usuario acepta:
   - Destruye la ventana del banco.
   - Llama a `iniciar_aplicacion()` para **volver a la pantalla de login**.

---

### 6. Funciones de arranque

```python
def abrir_ventana_banco(usuario):
    app = VentanaBanco(usuario)
    app.root.mainloop()
```

- Crea una instancia de `VentanaBanco` con el usuario autenticado.
- Inicia el bucle de eventos `mainloop()` de **esa nueva ventana**.

```python
def iniciar_aplicacion():
    root = tk.Tk()
    VentanaLogin(root)
    root.mainloop()
```

- **Punto de entrada gráfico**.
- Crea la ventana raíz, instancia `VentanaLogin` y entra en el bucle de eventos.

```python
if __name__ == "__main__":
    iniciar_aplicacion()
```

- **Guard de ejecución**: solo arranca la app si el script se ejecuta
  directamente, no si se importa como módulo.

---

## 🔄 Flujo de la aplicación

```
┌─────────────────┐
│  inicio programa │
└────────┬─────────┘
         ▼
┌─────────────────┐
│  VentanaLogin   │◄──────────────────────┐
└────────┬─────────┘                       │
         │ credenciales OK                 │
         ▼                                 │
┌─────────────────┐                        │
│  VentanaBanco   │                        │
│  ┌───────────┐  │                        │
│  │ Depositar │  │                        │
│  │ Retirar   │  │                        │
│  │ Consultar │  │                        │
│  │ Salir     │──┼────────────────────────┘
│  └───────────┘  │    cerrar_sesion()
└─────────────────┘
```

---

## 🗂 Formato de `usuarios.json`

```json
{
    "admin": {
        "password": "1234",
        "saldo": 1000.0,
        "nombre": "Administrador"
    },
    "juan": {
        "password": "5678",
        "saldo": 500.0,
        "nombre": "Juan Pérez"
    },
    "maria": {
        "password": "abcd",
        "saldo": 2500.0,
        "nombre": "María López"
    }
}
```

Puedes **editar este archivo manualmente** para agregar usuarios o modificar saldos
(cierra la app antes de editarlo para evitar conflictos).

---