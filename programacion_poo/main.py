# Este es el archivo principal del programa orientado a objetos
# Aqui traigo la clase Mascota que esta en el archivo mascota.py
from mascota import Mascota

# Cree dos mascotas para probar que la clase funciona
mascota1 = Mascota("Firulais", "perro", 3)
mascota2 = Mascota("Michi", "gato", 2)

# Muestro la informacion de la primera mascota y hago que suene
print("--- Mascota 1 ---")
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

print("")

# Hago lo mismo con la segunda mascota
print("--- Mascota 2 ---")
mascota2.mostrar_informacion()
mascota2.hacer_sonido()
