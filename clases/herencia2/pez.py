from clases.herencia1.animal import Animal

class Pez(Animal):
    
    def __init__(self,aleta):
        super().__init__(aleta)
        self.aleta = aleta #porpiedades
        
    def __str__(self):
        return +" "+ self.aleta  
      
    def nadar(self): #metodo funcional (acciones)
        print("Nadando...")
    
   