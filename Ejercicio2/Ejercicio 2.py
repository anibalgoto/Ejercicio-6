import tkinter as tk
from tkinter import ttk, messagebox
import pygame   # Para sonido del claxon
import math

# -----------------------------------------------------
#  Cargar pygame para sonido del claxon
# -----------------------------------------------------
try:
    pygame.mixer.init()
    SONIDO_CLAXON = pygame.mixer.Sound("claxon.wav")
except:
    SONIDO_CLAXON = None


# -----------------------------------------------------
#  Clases del Ejercicio 1 (mejoradas)
# -----------------------------------------------------
class Caja:
    def __init__(self, codigo, peso_kg, descripcion_carga, largo, ancho, altura):
        self.codigo = codigo
        self.peso_kg = peso_kg
        self.descripcion_carga = descripcion_carga
        self.largo = largo
        self.ancho = ancho
        self.altura = altura

    def __str__(self):
        return f"{self.codigo} | {self.peso_kg}kg | {self.descripcion_carga}"


class Camion:
    def __init__(self, matricula, conductor, capacidad_kg, descripcion_carga, rumbo, velocidad):
        self.matricula = matricula
        self.conductor = conductor
        self.capacidad_kg = capacidad_kg
        self.descripcion_carga = descripcion_carga
        self.setRumbo(rumbo)
        self.setVelocidad(velocidad)
        self.cajas = []

        # Posición para moverlo en el canvas
        self.x = 50
        self.y = 50

    def peso_total(self):
        return sum(c.peso_kg for c in self.cajas)

    def add_caja(self, caja):
        if self.peso_total() + caja.peso_kg <= self.capacidad_kg:
            self.cajas.append(caja)
            return True
        return False

    def setVelocidad(self, v):
        if v < 0: v = 0
        self.velocidad = v

    def setRumbo(self, r):
        if 0 <= r <= 359:
            self.rumbo = r

    def claxon(self):
        print("piiiiiiiii")

        if SONIDO_CLAXON:
            SONIDO_CLAXON.play()

    def mover(self):
        # Desplazamiento según rumbo
        rad = math.radians(self.rumbo)
        self.x += math.cos(rad) * (self.velocidad / 10)
        self.y += math.sin(rad) * (self.velocidad / 10)

    def __str__(self):
        info = (
            f"Camión {self.matricula}\n"
            f"Conductor: {self.conductor}\n"
            f"Capacidad: {self.capacidad_kg} kg\n"
            f"Carga: {self.descripcion_carga}\n"
            f"Rumbo: {self.rumbo}°\n"
            f"Velocidad: {self.velocidad} km/h\n"
            f"Cajas: {len(self.cajas)}\n"
            f"Peso total: {self.peso_total()} kg\n\n"
            "Listado de cajas:\n"
        )
        for c in self.cajas:
            info += "- " + str(c) + "\n"
        return info


# -----------------------------------------------------
#           APLICACIÓN CREATIVA
# -----------------------------------------------------
class App:
    def __init__(self, root):
        self.root = root
        root.title("Simulación de Camiones — Ejercicio 2 Creativo")

        self.camiones = []
        self.camion_activo = None

        self.crear_gui()

        # Llama al motor de animación
        self.animar()

    def crear_gui(self):
        # Panel izquierdo
        panel = tk.Frame(self.root, padx=10, pady=10)
        panel.pack(side="left", fill="y")

        # Canvas de movimiento
        self.canvas = tk.Canvas(self.root, width=600, height=400, bg="#e0f7fa")
        self.canvas.pack(side="right")

        # Selector de camión
        tk.Label(panel, text="Camión activo:").pack()
        self.combo = ttk.Combobox(panel, state="readonly", width=25)
        self.combo.pack(pady=5)
        self.combo.bind("<<ComboboxSelected>>", self.seleccionar_camion)

        tk.Button(panel, text="Mostrar información", command=self.mostrar_info).pack(pady=5)

        # Área de info
        self.info = tk.Text(panel, width=40, height=12)
        self.info.pack(pady=5)

        # Controles
        tk.Label(panel, text="Velocidad:").pack()
        self.vel_entry = tk.Entry(panel)
        self.vel_entry.pack()

        tk.Label(panel, text="Rumbo (0–359):").pack()
        self.rumbo_entry = tk.Entry(panel)
        self.rumbo_entry.pack()

        tk.Button(panel, text="Actualizar", command=self.actualizar_camion).pack(pady=5)
        tk.Button(panel, text="Claxon", command=self.tocar_claxon).pack(pady=5)

        # Crear cajas
        tk.Label(panel, text="Añadir caja").pack(pady=10)
        self.cod_entry = tk.Entry(panel)
        self.peso_entry = tk.Entry(panel)
        self.desc_entry = tk.Entry(panel)
        tk.Label(panel, text="Código").pack()
        self.cod_entry.pack()
        tk.Label(panel, text="Peso").pack()
        self.peso_entry.pack()
        tk.Label(panel, text="Descripción").pack()
        self.desc_entry.pack()

        tk.Button(panel, text="Agregar caja", command=self.agregar_caja).pack(pady=5)

        # Crear camión
        tk.Label(panel, text="Crear nuevo camión").pack(pady=10)
        self.mat_entry = tk.Entry(panel)
        self.con_entry = tk.Entry(panel)
        self.cap_entry = tk.Entry(panel)
        tk.Label(panel, text="Matrícula").pack()
        self.mat_entry.pack()
        tk.Label(panel, text="Conductor").pack()
        self.con_entry.pack()
        tk.Label(panel, text="Capacidad").pack()
        self.cap_entry.pack()

        tk.Button(panel, text="Crear camión", command=self.crear_camion).pack(pady=5)

    # -------------------------
    # Funciones de interfaz
    # -------------------------
    def actualizar_combo(self):
        self.combo["values"] = [c.matricula for c in self.camiones]
        if self.camiones:
            self.combo.current(0)
            self.camion_activo = self.camiones[0]

    def seleccionar_camion(self, event=None):
        idx = self.combo.current()
        self.camion_activo = self.camiones[idx]

    def mostrar_info(self):
        if self.camion_activo:
            self.info.delete("1.0", tk.END)
            self.info.insert(tk.END, str(self.camion_activo))

    def actualizar_camion(self):
        c = self.camion_activo
        if not c: return

        try:
            vel = int(self.vel_entry.get())
            rum = int(self.rumbo_entry.get())
        except:
            return messagebox.showerror("Error", "Velocidad y rumbo deben ser números")

        c.setVelocidad(vel)
        c.setRumbo(rum)
        self.mostrar_info()

    def agregar_caja(self):
        c = self.camion_activo
        if not c: return

        try:
            peso = float(self.peso_entry.get())
        except:
            return messagebox.showerror("Error", "Peso inválido")

        caja = Caja(self.cod_entry.get(), peso, self.desc_entry.get(), 1, 1, 1)

        if c.add_caja(caja):
            messagebox.showinfo("OK", "Caja añadida")
        else:
            messagebox.showerror("Capacidad", "¡Capacidad superada!")

        self.mostrar_info()

    def crear_camion(self):
        try:
            cap = float(self.cap_entry.get())
        except:
            return messagebox.showerror("Error", "Capacidad inválida")

        nuevo = Camion(
            self.mat_entry.get(),
            self.con_entry.get(),
            cap,
            "Nuevo",
            90,
            0
        )
        self.camiones.append(nuevo)
        self.actualizar_combo()

    def tocar_claxon(self):
        if self.camion_activo:
            self.camion_activo.claxon()

    # -------------------------
    # Animación de movimiento
    # -------------------------
    def animar(self):
        self.canvas.delete("all")

        # Dibuja camiones en el canvas
        for c in self.camiones:
            c.mover()
            self.dibujar_camion(c)

        # Repetir animación
        self.root.after(50, self.animar)

    def dibujar_camion(self, camion):
        # Cuerpo del camión
        x, y = camion.x, camion.y
        self.canvas.create_rectangle(x, y, x+80, y+40, fill="#90caf9", outline="black")

        # Dibuja cajas dentro del camión
        cx = x + 5
        cy = y + 5
        for caja in camion.cajas:
            self.canvas.create_rectangle(cx, cy, cx+10, cy+10, fill="#ffecb3")
            cx += 12
            if cx > x + 70:
                cx = x + 5
                cy += 12


# -----------------------------------------------------
# Lanzar aplicación
# -----------------------------------------------------
root = tk.Tk()
app = App(root)

# Crear camiones iniciales
c1 = Camion("1111-AAA", "Juan", 200, "Carga general", 90, 5)
c2 = Camion("2222-BBB", "Pedro", 250, "Carga frágil", 45, 4)

app.camiones.append(c1)
app.camiones.append(c2)
app.actualizar_combo()

root.mainloop()
