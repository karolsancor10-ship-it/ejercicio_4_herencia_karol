from clases.herencia1.animal import Animal

class Gato(Animal):
    
    def __init__(self,velocidad):
        super().__init__(velocidad)
        self.velocidad = velocidad
           
    def maullar(self):
        print("Maullando...")
    
    def __str__(self):
        return +" "+ self.velocidad