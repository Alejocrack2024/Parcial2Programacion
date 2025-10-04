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

def check_balance_pila(cadena): # 6) Sexto Ejercicio
    pila = Pila()
    parejas = {")": "(", "]": "[", "}": "{"}
    for i in range(len(cadena)):
        char = cadena[i]
        if char in parejas.values():  
            pila.insertar(char)
        elif char in parejas.keys():  
            if pila.esta_vacia():
                return "No Valido"
            if pila.inspeccionar() == parejas[char]:
                pila.quitar()
            else:
                return "No Valido"
    if pila.esta_vacia():
        return "Valido"
    else:
        return "No Valido"
print(check_balance_pila("{[()]}"))
print(check_balance_pila("{[(])}"))