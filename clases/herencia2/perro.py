from clases.herencia1.animal import Animal

class Perro(Animal):
    
    def __init__(self,fuerza_mordida):
        super().__init__(fuerza_mordida)
        self.fuerza_mordida = fuerza_mordida
           
    def ladrar(self):
        print("Ladrando...")
    
    def __str__(self):
        return +" "+ self.fuerza_mordida