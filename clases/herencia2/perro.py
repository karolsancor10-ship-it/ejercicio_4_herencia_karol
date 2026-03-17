from clases.herencia1.animal import Animal

class Perro(Animal):
    
    def __init__(self,especie,nombre,fuerza_mordida):
        super().__init__(especie,nombre)
        self.fuerza_mordida = fuerza_mordida
           
    def ladrar(self):
        print("Ladrando...")
    
    def __str__(self):
        return super().__str__() +" "+ str(self.fuerza_mordida)