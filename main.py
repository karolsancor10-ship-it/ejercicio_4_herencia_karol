from clases.herencia1.animal import Animal
from clases.herencia2.perro import Perro
from clases.herencia2.gato import Gato
from clases.herencia2.pez import Pez

def main():
    
    pz = Pez("Pez payaso","Nemo","disparejas")
    pz.respirar()
    pz.nadar()
    
    pr = Perro("Chihuahua","Clara","agudo")
    pr.respirar()
    pr.ladrar()
    
    gt = Gato("Atigrado","Paulo","10")
    gt.respirar()
    gt.velocidad()
    
if __name__ == '__main__':
    main()