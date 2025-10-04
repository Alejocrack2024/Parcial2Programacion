class Cola: # 4) Cuarto ejercicio

    def __init__(self, *args, **kwargs): # Inicializamos la funcion
        self.items = [] # agregamos elementos a la cola

    def esta_vacia(self): # verifica si la cola esta vacia
        if len(self.items) == 0:
            return True
        else:
            return False
        
    def encolar(self, elemento): # insertamos el elemento en ultimo de la cola
        self.items.append(elemento)

    def desencolar(self): # quitamos el primer elemento de la cola
        return self.items.pop(0)

    def size(self): # sirve para medir el tamaño de la cola
        return len(self.items)
    
    def inspeccionar(self): # inspecciona el primer elemento de la cola
        return self.items[0]

    def __str__(self):
        return f"Cola con {self.size()} elementos. Contenido: {self.items}"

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