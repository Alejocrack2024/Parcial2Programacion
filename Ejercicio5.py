class Pila: #4) Cuarto ejercicio

    def __init__(self, *args, **kwargs):# Inicializamos la funcion
        self.items = [] # agregamos elementos a la pila 
    
    def size(self): # sirve para medir el tamaño de la pila
        return len(self.items)

    def insertar(self, elemento):#insertamos el elemento en la final de la pila
        self.items.append(elemento)
    
    def quitar(self): # quitamos el ultimo elemento de la pila
        if len(self.items) == 0:
            print("Pila vacía")
        else:
            self.items.pop()
    
    def inspeccionar(self): # inspecciona el ultimo elemento de la pila
        return self.items[-1]

    def esta_vacia(self): # verifica si la pila esta vacia
        if len(self.items) == 0:
            return True
        else:
            return False

    def __str__(self):
        return f"Pila con {self.size()} elementos. Contenido: {self.items}"

def invertir_cadena(lista): #5) Quinto Ejercicio
    pila = Pila()
    for c in lista:
        pila.insertar(c)
    invertida = ""
    while not pila.esta_vacia():
        car = pila.inspeccionar()
        invertida += car
        pila.quitar()
    return invertida
lista = ["H","o","l","a"," ","m","u","n","d","o"]
print(invertir_cadena(lista))