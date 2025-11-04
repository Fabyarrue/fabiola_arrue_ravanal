# Fabiola_Arrue_Tarea2_tienda_menu_funciones.py
# -------------------------------------------------------
# Programa GUI (customtkinter) con menú por entrada manual (1–3),
# validación explícita con mensaje de error estilizado (CTkToplevel),
# funciones separadas para cada operación y recursividad didáctica al salir.
#
# Estructura:
#  - Pantalla inicial: listado informativo de opciones + Entry 1–3 + Aceptar
#  - Opción 1: Descuento mayorista (unidades ≥ 1)
#  - Opción 2: Área lateral del cilindro (π = 3.1416)
#  - Opción 3: Salida con cuenta regresiva (recursiva)
# -------------------------------------------------------

import customtkinter as ctk

# ------------------ CONSTANTES ------------------
PI = 3.1416
PRECIO_UNITARIO = 40.0

# ------------------ LÓGICA DEL PROGRAMA ------------------
def calcular_descuento(unidades: int, precio_unitario: float = PRECIO_UNITARIO) -> dict:
    """
    Calcula el total a pagar con descuento por compra mayorista.

    Reglas:
        - 10..19 unidades: 15%
        - 20 o más: 25%
        - <10 unidades: 0%

    Args:
        unidades (int): cantidad de unidades (entero >= 1).
        precio_unitario (float): precio base por unidad (por defecto, 40.0).

    Returns:
        dict: resumen con porcentaje aplicado, subtotal, monto de descuento y total.
              Todos los montos redondeados a 2 decimales.

    Raises:
        ValueError: si 'unidades' < 1 o no es entero válido.
    """
    if not isinstance(unidades, int):
        raise ValueError("La cantidad de unidades debe ser un entero (sin decimales).")
    if unidades < 1:
        raise ValueError("La cantidad de unidades debe ser un entero ≥ 1.")

    if unidades >= 20:
        descuento = 0.25
    elif unidades >= 10:
        descuento = 0.15
    else:
        descuento = 0.0

    subtotal = unidades * precio_unitario
    monto_descuento = subtotal * descuento
    total = subtotal - monto_descuento

    return {
        "unidades": unidades,
        "precio_unitario": round(precio_unitario, 2),
        "descuento_pct": descuento,
        "subtotal": round(subtotal, 2),
        "descuento": round(monto_descuento, 2),
        "total": round(total, 2),
    }


def calcular_area_cilindro(radio: float, altura: float) -> float:
    """
    Calcula el área lateral de un cilindro:
        A_l = 2 * π * r * h
    (Consigna: usar π ≈ 3.1416)

    Args:
        radio (float): radio de la base (> 0).
        altura (float): altura del cilindro (> 0).

    Returns:
        float: área lateral.

    Raises:
        ValueError: si 'radio' o 'altura' no son > 0.
    """
    if radio <= 0 or altura <= 0:
        raise ValueError("Radio y altura deben ser mayores que cero.")
    return 2 * PI * radio * altura


def cuenta_regresiva(callback, n: int = 3):
    """
    Muestra una cuenta regresiva mediante recursividad y luego ejecuta un cierre.

    Patrón:
        - Caso base: n == 0 → callback(done=True)
        - Caso recursivo: mostrar n y volver a llamarse con n-1

    Args:
        callback (callable): función para mostrar cada línea en la GUI.
        n (int, opcional): segundos de inicio. Por defecto 3.

    Returns:
        callable | None: función que programa la siguiente llamada (para usar con after),
        o None si terminó.
    """
    if n == 0:
        callback("Sistema cerrado con éxito.\n", done=True)
        return None
    else:
        callback(f"Cerrando sistema en... {n}\n")
        return lambda: cuenta_regresiva(callback, n - 1)


# ------------------ INTERFAZ GRÁFICA ------------------
ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")


class App(ctk.CTk):
    """
    Aplicación principal.

    Flujo:
        - Menú por entrada manual 1–3 (valida y muestra error si corresponde).
        - Formularios específicos para cada opción.
        - Botones "Volver al menú" en opciones 1 y 2.
        - Salida con recursividad (opción 3).
    """

    def __init__(self):
        super().__init__()
        self.title("Sistema de Tienda - Funciones Python (Semana 2)")
        # Ventana más compacta y proporcionada
        self.geometry("480x364")
        self.minsize(460, 340)

        # Contenedor raíz
        self.container = ctk.CTkFrame(self)
        self.container.pack(fill="both", expand=True, padx=16, pady=16)

        # Render inicial
        self.render_menu()

    # ---------- Diálogo de error con estilo ----------
    def show_error(self, title: str, message: str):
        """Diálogo de error con estilo CTk, modal y centrado."""
        win = ctk.CTkToplevel(self)
        win.title(title)
        win.resizable(False, False)
        win.transient(self)
        win.grab_set()  # modal

        # Centrar sobre la ventana principal
        self.update_idletasks()
        x = self.winfo_x() + (self.winfo_width() // 2) - 180
        y = self.winfo_y() + (self.winfo_height() // 2) - 90
        win.geometry(f"360x180+{x}+{y}")

        # Contenido
        frame = ctk.CTkFrame(win, corner_radius=8)
        frame.pack(fill="both", expand=True, padx=14, pady=14)

        lbl_title = ctk.CTkLabel(frame, text=title, font=ctk.CTkFont(size=16, weight="bold"))
        lbl_title.pack(anchor="w", pady=(6, 4))

        lbl_msg = ctk.CTkLabel(frame, text=message, justify="left", wraplength=320)
        lbl_msg.pack(anchor="w", pady=(0, 12))

        btn = ctk.CTkButton(frame, text="Cerrar", command=win.destroy)
        btn.pack(pady=(4, 8))
        btn.focus_set()

    # ---------- Utilidades de render ----------
    def clear_container(self):
        """Elimina todos los widgets del contenedor principal."""
        for w in self.container.winfo_children():
            w.destroy()

    def back_to_menu(self):
        """Vuelve a mostrar el menú inicial."""
        self.render_menu()

    # ---------- Pantalla: Menú por entrada manual ----------
    def render_menu(self):
        """Muestra el listado informativo, el Entry de opción (1–3) y valida."""
        self.clear_container()

        # Título
        ctk.CTkLabel(
            self.container,
            text="Seleccione una opción (ingrese 1–3):",
            font=ctk.CTkFont(size=17, weight="bold"),
        ).pack(anchor="w", pady=(4, 8))

        # Listado informativo (no clicable)
        listado = (
            "1) Calcular descuento por compra mayorista\n"
            "2) Calcular el área lateral de un cilindro (A = 2·π·r·h, π=3.1416)\n"
            "3) Salir del sistema"
        )
        info = ctk.CTkLabel(self.container, text=listado, justify="left")
        info.pack(anchor="w", pady=(0, 12))

        # Entrada + botón Aceptar
        entry_frame = ctk.CTkFrame(self.container)
        entry_frame.pack(fill="x", pady=(8, 12))
        ctk.CTkLabel(entry_frame, text="Opción:").pack(side="left", padx=(10, 6), pady=10)
        self.entry_opcion = ctk.CTkEntry(entry_frame, width=100, placeholder_text="1-3")
        self.entry_opcion.pack(side="left", padx=(0, 8), pady=10)

        def on_accept():
            """Valida la opción ingresada y despacha a la pantalla correspondiente."""
            valor = (self.entry_opcion.get() or "").strip()
            if valor not in ("1", "2", "3"):
                # Mensaje de error estilizado (modal)
                self.show_error("Error", "Opción inválida. Debe ser 1, 2 o 3.")
                # Reenfocar para reintentar rápidamente
                self.entry_opcion.focus_set()
                self.entry_opcion.select_range(0, "end")
                return
            if valor == "1":
                self.render_opcion_descuento()
            elif valor == "2":
                self.render_opcion_cilindro()
            else:
                self.render_opcion_salida()

        btn = ctk.CTkButton(self.container, text="Aceptar", command=on_accept)
        btn.pack(pady=(4, 12))

        # Permitir Enter como atajo
        self.bind("<Return>", lambda e: on_accept())
        self.entry_opcion.focus_set()

    # ---------- Opción 1: Descuento ----------
    def render_opcion_descuento(self):
        """Formulario para calcular descuento mayorista (unidades ≥ 1)."""
        self.clear_container()

        ctk.CTkLabel(
            self.container,
            text="Opción 1 — Descuento por compra mayorista",
            font=ctk.CTkFont(size=17, weight="bold"),
        ).pack(anchor="w", pady=(4, 8))

        ctk.CTkLabel(
            self.container,
            text=f"Reglas: 10–19 → 15%, 20+ → 25%. Precio base: ${PRECIO_UNITARIO:.2f}/prenda.",
            justify="left",
        ).pack(anchor="w", pady=(0, 6))

        # Entrada
        form = ctk.CTkFrame(self.container)
        form.pack(fill="x", pady=(6, 8))
        ctk.CTkLabel(form, text="Unidades (entero ≥ 1):").pack(side="left", padx=(10, 6), pady=8)
        entry_u = ctk.CTkEntry(form, width=120, placeholder_text="p. ej. 12")
        entry_u.pack(side="left", padx=6, pady=8)

        # Resultado (altura reducida para que entren botones en 480x364)
        resultado = ctk.CTkTextbox(self.container, height=120)
        resultado.pack(fill="both", expand=True, padx=10, pady=(8, 12))
        resultado.configure(state="disabled")

        def calcular():
            """Valida la entrada, ejecuta la función y muestra el resumen."""
            try:
                unidades = int((entry_u.get() or "").strip())
                if unidades < 1:
                    raise ValueError("Ingrese un entero ≥ 1 en 'Unidades'.")
                datos = calcular_descuento(unidades, PRECIO_UNITARIO)
                lineas = [
                    f"Unidades: {datos['unidades']}",
                    f"Precio unitario: ${datos['precio_unitario']:.2f}",
                    f"Descuento aplicado: {int(datos['descuento_pct']*100)}%",
                    f"Subtotal: ${datos['subtotal']:.2f}",
                    f"Monto descuento: -${datos['descuento']:.2f}",
                    f"Total a pagar: ${datos['total']:.2f}",
                ]
                resultado.configure(state="normal")
                resultado.delete("1.0", "end")
                resultado.insert("1.0", "\n".join(lineas))
                resultado.configure(state="disabled")
            except ValueError as e:
                self.show_error("Error", str(e))
                entry_u.focus_set()
                entry_u.select_range(0, "end")

        # Botones centrados uno al lado del otro
        btns = ctk.CTkFrame(self.container)
        btns.pack(pady=(0, 8))
        ctk.CTkButton(btns, text="Calcular", command=calcular).pack(side="left", padx=10, pady=8)
        ctk.CTkButton(btns, text="Volver al menú", command=self.back_to_menu).pack(side="left", padx=10, pady=8)

        entry_u.focus_set()

    # ---------- Opción 2: Área lateral del cilindro ----------
    def render_opcion_cilindro(self):
        """Formulario para calcular el área lateral del cilindro (π = 3.1416)."""
        self.clear_container()

        ctk.CTkLabel(
            self.container,
            text="Opción 2 — Área lateral del cilindro",
            font=ctk.CTkFont(size=17, weight="bold"),
        ).pack(anchor="w", pady=(4, 8))

        ctk.CTkLabel(
            self.container,
            text="Fórmula: A = 2 · π · r · h (con π = 3.1416 por consigna).",
            justify="left",
        ).pack(anchor="w", pady=(0, 6))

        # Entradas
        form = ctk.CTkFrame(self.container)
        form.pack(fill="x", pady=(6, 8))
        ctk.CTkLabel(form, text="Radio (real > 0):").pack(side="left", padx=(10, 6), pady=8)
        entry_r = ctk.CTkEntry(form, width=120, placeholder_text="p. ej. 5")
        entry_r.pack(side="left", padx=6, pady=8)

        ctk.CTkLabel(form, text="Altura (real > 0):").pack(side="left", padx=(16, 6), pady=8)
        entry_h = ctk.CTkEntry(form, width=120, placeholder_text="p. ej. 10")
        entry_h.pack(side="left", padx=6, pady=8)

        # Resultado (altura reducida para que entren botones en 480x364)
        resultado = ctk.CTkTextbox(self.container, height=120)
        resultado.pack(fill="both", expand=True, padx=10, pady=(8, 12))
        resultado.configure(state="disabled")

        def calcular():
            """Valida entradas, ejecuta el cálculo y muestra el resultado."""
            try:
                r = float((entry_r.get() or "").strip().replace(",", "."))
                h = float((entry_h.get() or "").strip().replace(",", "."))
                if r <= 0 or h <= 0:
                    raise ValueError("Radio y altura deben ser números mayores que 0.")
                area = calcular_area_cilindro(r, h)
                resultado.configure(state="normal")
                resultado.delete("1.0", "end")
                resultado.insert(
                    "1.0",
                    f"Radio: {r}\nAltura: {h}\nπ utilizado: {PI}\nÁrea lateral: {area:.2f} unidades cuadradas",
                )
                resultado.configure(state="disabled")
            except ValueError as e:
                self.show_error("Error", str(e))
                entry_r.focus_set()
                entry_r.select_range(0, "end")

        # Botones centrados uno al lado del otro
        btns = ctk.CTkFrame(self.container)
        btns.pack(pady=(0, 8))
        ctk.CTkButton(btns, text="Calcular", command=calcular).pack(side="left", padx=10, pady=8)
        ctk.CTkButton(btns, text="Volver al menú", command=self.back_to_menu).pack(side="left", padx=10, pady=8)

        entry_r.focus_set()

    # ---------- Opción 3: Salida con recursividad ----------
    def render_opcion_salida(self):
        """Muestra la cuenta regresiva recursiva y cierra la aplicación."""
        self.clear_container()

        ctk.CTkLabel(
            self.container,
            text="Opción 3 — Salir del sistema",
            font=ctk.CTkFont(size=17, weight="bold"),
        ).pack(anchor="w", pady=(4, 8))

        box = ctk.CTkTextbox(self.container, height=140)
        box.pack(fill="both", expand=True, padx=10, pady=(8, 12))
        box.configure(state="normal")
        box.delete("1.0", "end")

        def mostrar_linea(texto: str, done: bool = False):
            """Imprime una línea en la caja de texto y cierra si 'done' es True."""
            box.insert("end", texto)
            box.see("end")
            if done:
                box.configure(state="disabled")
                self.after(1200, self.destroy)

        def ejecutar_recursiva(func):
            siguiente = func()
            if siguiente:
                self.after(1000, lambda: ejecutar_recursiva(siguiente))

        # Inicia la recursividad
        ejecutar_recursiva(cuenta_regresiva(mostrar_linea))


# ------------------ EJECUCIÓN ------------------
if __name__ == "__main__":
    App().mainloop()
