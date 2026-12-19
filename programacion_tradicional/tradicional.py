# Programa de gestión de mascotas usando Programación Tradicional
# No se utilizan clases ni objetos, solo variables y funciones.


def registrar_mascota():
    """Solicita los datos de la mascota por teclado y los retorna."""
    print("=== Registro de Mascota (Programación Tradicional) ===")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie (ej. Perro, Gato, Ave): ")
    edad = input("Ingrese la edad de la mascota (en años): ")
    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    """Muestra en pantalla la información registrada de la mascota."""
    print("\n--- Información de la Mascota ---")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad} años")
    print("-" * 33)


def main():
    """Función principal que coordina la ejecución del programa."""
    nombre_mascota, especie_mascota, edad_mascota = registrar_mascota()
    mostrar_informacion(nombre_mascota, especie_mascota, edad_mascota)


# Punto de entrada del programa
if __name__ == "__main__":
    main()