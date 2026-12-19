# Tarea Semana 3: Comparación entre Programación Tradicional y POO en Python

**Estudiante:** María Gualli 

## Descripción de los programas
Este repositorio contiene dos soluciones en Python para un sistema básico de registro y visualización de mascotas (nombre, especie y edad):

1. **Programación Tradicional (`programacion_tradicional/tradicional.py`):** Resuelve el problema utilizando únicamente variables y funciones. Solicita los datos de la mascota por teclado y los muestra en pantalla de forma organizada, sin emplear clases ni objetos.
2. **Programación Orientada a Objetos (`programacion_poo/`):** Separa la lógica en dos archivos: `mascota.py` (donde se define la clase `Mascota` con sus atributos y los métodos `mostrar_informacion()` y `hacer_sonido()`) y `main.py` (donde se crean dos objetos a partir de la clase y se ejecutan sus métodos).

## Reflexión sobre las diferencias encontradas
* **Organización del código:** En la programación tradicional todo el flujo se concentra en funciones sueltas y variables que se pasan como parámetros. En POO, el código se organiza de forma modular alrededor de entidades (clases), separando la definición (`mascota.py`) de su ejecución (`main.py`).
* **Gestión de la información y reutilización:** En POO los datos y las acciones que operan sobre ellos están encapsulados en un mismo objeto. Esto facilita crear múltiples mascotas (`mascota1`, `mascota2`, etc.) sin duplicar variables ni lógica, haciendo el código más escalable y fácil de mantener.