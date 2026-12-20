class Automovil:
    """Clase que representa un automóvil del mundo real."""

    def __init__(self, marca, modelo, anio, color):
        # Definición de al menos tres atributos (aquí hay cuatro)
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.color = color
        self.velocidad = 0  # Atributo adicional de estado

    # Método 1: Mostrar la información completa del vehículo
    def mostrar_informacion(self):
        print(f"Vehículo: {self.marca} {self.modelo} ({self.anio}) - Color: {self.color}")

    # Método 2: Aumentar la velocidad del vehículo
    def acelerar(self, incremento):
        self.velocidad += incremento
        print(f"El {self.marca} {self.modelo} aceleró. Velocidad actual: {self.velocidad} km/h.")

    # Método 3: Detener el vehículo
    def frenar(self):
        self.velocidad = 0
        print(f"El {self.marca} {self.modelo} se ha detenido.")


# --- Ejecución principal y creación de objetos ---
if __name__ == "__main__":
    print("--- Registro de Automóviles ---\n")

    # Creación del primer objeto (instancia)
    auto1 = Automovil("Toyota", "Corolla", 2022, "Blanco")
    auto1.mostrar_informacion()
    auto1.acelerar(50)
    auto1.acelerar(20)
    auto1.frenar()

    print("\n" + "-" * 30 + "\n")

    # Creación del segundo objeto (instancia)
    auto2 = Automovil("Chevrolet", "Onix", 2024, "Gris")
    auto2.mostrar_informacion()
    auto2.acelerar(60)
    auto2.frenar()
