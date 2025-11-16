class Caja:
    def __init__(self, codigo, peso_kg, descripcion_carga, largo, ancho, altura):
        self.codigo = codigo
        self.peso_kg = peso_kg
        self.descripcion_carga = descripcion_carga
        self.largo = largo
        self.ancho = ancho
        self.altura = altura

    def __str__(self):
        return (
            f"[Caja {self.codigo}] "
            f"Peso: {self.peso_kg} kg | Desc: {self.descripcion_carga} | "
            f"Dimensiones: {self.largo}x{self.ancho}x{self.altura}"
        )

class Camion:
    def __init__(self, matricula, conductor, capacidad_kg, descripcion_carga, rumbo, velocidad):
        self.matricula = matricula
        self.conductor = conductor
        self.capacidad_kg = capacidad_kg
        self.descripcion_carga = descripcion_carga
        self.setRumbo(rumbo)
        self.setVelocidad(velocidad)
        self.cajas = []

    def peso_total(self):
        return sum(caja.peso_kg for caja in self.cajas)

    def añadir_caja(self, caja):
        nuevo_peso = self.peso_total() + caja.peso_kg
        if nuevo_peso <= self.capacidad_kg:
            self.cajas.append(caja)
            print(f"Caja {caja.codigo} añadida al camión {self.matricula}.")
        else:
            print(f"No se puede añadir la caja {caja.codigo}: "
                  "supera la capacidad del camión.")

    def setVelocidad(self, nueva_velocidad):
        if nueva_velocidad < 0:
            print("La velocidad no puede ser negativa.")
        else:
            self.velocidad = nueva_velocidad

    def setRumbo(self, nuevo_rumbo):
        if 1 <= nuevo_rumbo <= 359:
            self.rumbo = nuevo_rumbo
        else:
            print("El rumbo debe estar entre 1 y 359 grados.")
            self.rumbo = 0

    def claxon(self):
        print(f"Camión {self.matricula} → piiiiiii")

    def __str__(self):
        cajas_info = "\n".join("   - " + str(caja) for caja in self.cajas)
        if not cajas_info:
            cajas_info = "   (sin cajas)"

        return (
            f"\n=== CAMIÓN {self.matricula} ===\n"
            f"Conductor: {self.conductor}\n"
            f"Capacidad: {self.capacidad_kg} kg\n"
            f"Descripción carga: {self.descripcion_carga}\n"
            f"Rumbo: {self.rumbo} grados\n"
            f"Velocidad: {self.velocidad} km/h\n"
            f"Cajas: {len(self.cajas)}\n"
            f"Peso total cargado: {self.peso_total()} kg\n"
            f"Listado de cajas:\n{cajas_info}\n"
        )

#PROGRAMA PRINCIPAL

def crear_cajas_iniciales():
    return [
        Caja("A1", 50, "Ropa", 1, 1, 1),
        Caja("A2", 30, "Libros", 1, 1, 1),
        Caja("A3", 20, "Comida", 1, 1, 1),
    ]

def crear_cajas_iniciales_2():
    return [
        Caja("B1", 40, "Juguetes", 1, 1, 1),
        Caja("B2", 25, "Electrónica", 1, 1, 1),
        Caja("B3", 35, "Herramientas", 1, 1, 1),
    ]

camion1 = Camion("1234-ABC", "Juan", 200, "Mercancías varias", 90, 60)
camion2 = Camion("4321-CBA", "Pedro", 250, "Carga frágil", 120, 70)

for caja in crear_cajas_iniciales():
    camion1.añadir_caja(caja)

for caja in crear_cajas_iniciales_2():
    camion2.añadir_caja(caja)

print("INFORMACIÓN INICIAL")
print(camion1)
print(camion2)

extras_camion1 = [
    Caja("X1", 40, "Extra1", 1, 1, 1),
    Caja("X2", 35, "Extra2", 1, 1, 1)
]

extras_camion2 = [
    Caja("Y1", 10, "Extra3", 1, 1, 1),
    Caja("Y2", 15, "Extra4", 1, 1, 1),
    Caja("Y3", 50, "Extra5", 1, 1, 1)
]

for caja in extras_camion1:
    camion1.añadir_caja(caja)
