#Que es la programación orientada a objetos?
#R. Es un paradigma que organiza el código alrrededor de "objetos" (datos y comportamientos) en lugar de funciones y lógica.

#En qué se diferencia de la programación estructurada?
#R. En que la programación estructurada se enfoca en los pasos a seguir mientras que la programación orientada a objetos se enfoca en los elementos que interactuan

#CLASE SIMPLE
class Perro:
    def __init__(self, nombre, edad, raza):
        self.nombre = nombre
        self.edad = edad
        self.raza = raza

    def ladrar(self):
        print("¡Guau!")


perro = Perro("Bartolomé","14 años","poodle")
perro.ladrar()

#DIFERENCIA ENTRE CLASE, INSTACIA Y OBJETO.
#Clase: forma de ordenar el código para que sea más facil de leer.
#Instancia: combina datos y comportamientos.
#Objeto: instancia concreta de una clase.

#DIFERENCIA ENTRE ATRIBUTO Y ESTADO.
#Atributo: representación concreta y especifica de una clase. reside en la memoria del ordenador.
#Estado: situación específica en la que se encuentra un objeto en un momento concreto.

#DIFERENCIA ENTRE MÉTODO Y COMPORTAMIENTO.
#Método: implementación concreta del código. Es la función.
#Comportamiento: capacidad o acción que define lo que un objeto puede realizar.

#MODIFICACIÓN CLASE SIMPLE CON ENCAPSULAMIENTO.

class Perro:
    def __init__(self, nombre, edad, raza):
        self._nombre = nombre
        self._edad = edad
        self._raza = raza
    
    def ladrar(self):
     print("¡Guau!")

    def mostrar_info(self):
        return(f"Perro:{self._nombre}, Edad:{self._edad}, Raza:{self._raza}")
    
    #QUE SIGNIFICA ABSTRACCIÓN:
    #R. acción de extraer información/caracteristicas que nos importan de un objeto.
    # queda directamente relacionada cuando definimos que dentro la clase perro decidimos que nos interesaría definir un nombre, una edad y una raza en especifica.
