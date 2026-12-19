# Programa principal que instancia y utiliza objetos de la clase Mascota

from mascota import Mascota


def main():
    print("=== Gestión de Mascotas (Programación Orientada a Objetos) ===\n")

    # Creación de al menos dos objetos de la clase Mascota
    mascota1 = Mascota("Max", "Perro", 3)
    mascota2 = Mascota("Luna", "Gato", 2)

    # Ejecución de métodos para el primer objeto
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    # Ejecución de métodos para el segundo objeto
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()


# Punto de entrada del programa
if __name__ == "__main__":
    main()