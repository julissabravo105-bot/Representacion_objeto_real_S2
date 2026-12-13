# Programa para representar mascotas utilizando clases y objetos

class Mascota:

    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def presentar(self):
        print("Hola, soy", self.nombre)
        print("Soy un", self.especie)
        print("Tengo", self.edad, "años.")

    def cumplir_años(self):
        self.edad = self.edad + 1
        print(self.nombre, "ahora tiene", self.edad, "años.")


# Crear dos objetos de la clase Mascota

mascota1 = Mascota("Buddy", "Perro", 2)
mascota2 = Mascota("Peluza", "Gato", 1)


# Mostrar información de las mascotas

print("INFORMACIÓN DE LAS MASCOTAS")
print("----------------------------")

mascota1.presentar()
print("----------------------------")

mascota2.presentar()
print("----------------------------")

# Aumentar la edad de las mascotas

print("ACTUALIZACIÓN DE EDAD")
print("----------------------------")

mascota1.cumplir_años()
mascota2.cumplir_años()