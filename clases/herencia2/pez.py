from clases.herencia1.animal import Animal

class Pez(Animal):
    
    def __init__(self,especie,nombre,aleta):
        super().__init__(especie,nombre)
        self.aleta = aleta #porpiedades
        
    def __str__(self):
        return super().__str__()+" "+ str(self.aleta  )
      
    def nadar(self): #metodo funcional (acciones)
        print("Nadando...")
    
   