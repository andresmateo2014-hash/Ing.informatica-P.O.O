class PersonajeMedieval:
    def __init__(self, nombre):
        self.nombre = nombre
    def presentarse(self):
        print(f"Soy {self.nombre}, y soy un arquero en busca de artefactos.")
class Arquero(PersonajeMedieval):
    def __init__(self, nombre):
        super().__init__(nombre)
class npc:
    def __init__(self, nombre):
        self.nombre = nombre
    def presentarse(self):
        print(f"Soy {self.nombre}, y protegere a mi amado.")
class Fantasma(npc):
    def __init__(self, nombre):
        super().__init__(nombre)
arquero = Arquero("liornet")
fantasma = Fantasma("juns")

arquero.presentarse()
fantasma.presentarse()
