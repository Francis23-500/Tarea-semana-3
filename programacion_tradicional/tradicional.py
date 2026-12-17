# Aqui hice el programa con programacion tradicional
# Solo use variables y funciones, no use clases ni objetos

# Esta funcion la hice para pedir los datos de la mascota por teclado
def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = input("Ingrese la edad de la mascota: ")
    return nombre, especie, edad

# Con esta funcion muestro la informacion que registre antes
def mostrar_mascota(nombre, especie, edad):
    print("")
    print("--- Informacion de la mascota ---")
    print("Nombre: " + nombre)
    print("Especie: " + especie)
    print("Edad: " + edad + " años")

# Aqui empieza el programa, primero registro los datos y despues los muestro
nombre, especie, edad = registrar_mascota()
mostrar_mascota(nombre, especie, edad)
