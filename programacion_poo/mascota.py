# Definición de la clase Mascota aplicando Programación Orientada a Objetos


class Mascota:
    """Representa una mascota del mundo real con sus atributos y comportamientos."""

    def __init__(self, nombre, especie, edad):
        """Constructor que inicializa los atributos de la mascota."""
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra la información organizada de la mascota."""
        print("--- Información de la Mascota ---")
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} años")

    def hacer_sonido(self):
        """Emite un sonido característico según la especie de la mascota."""
        especie_lower = self.especie.lower()
        if especie_lower == "perro":
            print(f"{self.nombre} dice: ¡Guau, guau!")
        elif especie_lower == "gato":
            print(f"{self.nombre} dice: ¡Miau, miau!")
        elif especie_lower == "ave":
            print(f"{self.nombre} dice: ¡Pío, pío!")
        else:
            print(f"{self.nombre} hace un sonido característico de {self.especie}.")
        print("-" * 33)