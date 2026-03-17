from clases.herencia1.animal import Animal
from clases.herencia2.perro import Perro
from clases.herencia2.gato import Gato
from clases.herencia2.pez import Pez

def main():
    
    pz = Pez("Pez payaso","Nemo", 2)
    print(pz)
    pz.respirar()
    pz.nadar()
    
    pr = Perro("Chihuahua","Clara","agudo")
    print(pr)
    pr.respirar()
    pr.ladrar()
    
    gt = Gato("Atigrado","Paulo",10)
    print(gt)
    gt.respirar()
    gt.maullar()
    
if __name__ == '__main__':
    main()