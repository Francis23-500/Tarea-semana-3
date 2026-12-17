# En este archivo cree la clase Mascota
# Aqui pongo los atributos y lo que la mascota puede hacer

class Mascota:
    # Este es el constructor, aqui guardo el nombre la especie y la edad
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Con este metodo muestro los datos de la mascota
    def mostrar_informacion(self):
        print("Nombre: " + self.nombre)
        print("Especie: " + self.especie)
        print("Edad: " + str(self.edad) + " años")

    # Aqui hago que la mascota haga un sonido segun si es perro o gato
    def hacer_sonido(self):
        if self.especie == "perro":
            print(self.nombre + " dice: Guau Guau")
        elif self.especie == "gato":
            print(self.nombre + " dice: Miau Miau")
        else:
            print(self.nombre + " hace un sonido")
