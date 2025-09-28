# -*- coding: utf-8 -*-
"""
Programa para gestionar estudiantes:
- Agregar estudiantes
- Eliminar estudiantes
- Calcular promedio
- Mostrar estudiantes
- Guardar y cargar datos automáticamente
"""

import json
import os
import sys
import io

# Forzar salida en UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

ARCHIVO = "estudiantes.json"
estudiantes = []  # Lista en memoria


def cargar_estudiantes():
    """Cargar estudiantes desde el archivo JSON si existe."""
    global estudiantes
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            estudiantes = json.load(f)
    else:
        estudiantes = []


def guardar_estudiantes():
    """Guardar estudiantes en el archivo JSON."""
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(estudiantes, f, indent=4, ensure_ascii=False)


def agregar_estudiante():
    nombre = input("Ingrese el nombre del estudiante: ").strip()
    edad = int(input("Ingrese la edad del estudiante: "))

    calificaciones = []
    for i in range(4):  # 4 materias
        materia = input(f"Ingrese el nombre de la materia {i+1}: ").strip()
        nota = float(input(f"Ingrese la calificación de {materia}: "))
        calificaciones.append({"materia": materia, "nota": nota})

    estudiante = {
        "nombre": nombre,
        "edad": edad,
        "calificaciones": calificaciones
    }

    estudiantes.append(estudiante)
    guardar_estudiantes()
    print(f"\nEstudiante {nombre} agregado correctamente.\n")


def eliminar_estudiante():
    nombre = input("Ingrese el nombre del estudiante a eliminar: ").strip().lower()
    for estudiante in estudiantes:
        if estudiante["nombre"].strip().lower() == nombre:
            estudiantes.remove(estudiante)
            guardar_estudiantes()
            print(f"\nEstudiante {estudiante['nombre']} eliminado correctamente.\n")
            return
    print(f"\nNo se encontró un estudiante con el nombre {nombre}.\n")


def promedio_estudiante():
    nombre = input("Ingrese el nombre del estudiante para calcular su promedio: ").strip().lower()
    for estudiante in estudiantes:
        if estudiante["nombre"].strip().lower() == nombre:
            notas = [c["nota"] for c in estudiante["calificaciones"]]
            promedio = sum(notas) / len(notas)
            print(f"\nEl promedio de {estudiante['nombre']} es: {promedio:.2f}\n")
            return
    print(f"\nNo se encontró un estudiante con el nombre {nombre}.\n")


def mostrar_estudiantes():
    if not estudiantes:
        print("\nNo hay estudiantes registrados.\n")
        return

    print("\nLista de estudiantes:")
    for est in estudiantes:
        print(f"- {est['nombre']} (Edad: {est['edad']})")
        for c in est["calificaciones"]:
            print(f"   {c['materia']}: {c['nota']}")
    print()


def menu():
    cargar_estudiantes()  # Cargar datos al iniciar
    while True:
        print("===== MENÚ PRINCIPAL =====")
        print("1. Agregar estudiante")
        print("2. Eliminar estudiante")
        print("3. Calcular promedio de un estudiante")
        print("4. Mostrar todos los estudiantes")
        print("5. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            agregar_estudiante()
        elif opcion == "2":
            eliminar_estudiante()
        elif opcion == "3":
            promedio_estudiante()
        elif opcion == "4":
            mostrar_estudiantes()
        elif opcion == "5":
            print("\nSaliendo del programa...")
            break
        else:
            print("\nOpción no válida, intente de nuevo.\n")


# Ejecutar menú
if __name__ == "__main__":
    menu()
