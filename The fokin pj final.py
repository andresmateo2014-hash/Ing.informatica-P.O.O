class Personaje:
    def __init__(self, tipo, nombre, equipo_especial, vidas, resistencia, habilidades, oficio,
                 destreza, fuerza, resistencia_fisica):
        self.descripcion = ("Liornet es un cazador el cual busca la forma de revivir a su amada juns tras un tragico destino su alma quedo atrapada por en el mundo terrenal," \
        "sin embargo gracias a un espiritul ancestral los guia para para completar su mision aun que esto solo sera el inicio  de la peores de las tragedias"
        )

        self.tipo = tipo
        self.nombre = nombre
        self.equipo_especial = equipo_especial
        self.vidas = vidas
        self.resistencia = resistencia
        self.habilidades = habilidades
        self.oficio = oficio
        
        self.destreza = destreza
        self.fuerza = fuerza
        self.resistencia_fisica = resistencia_fisica
        
        self.acompañante = "Juns (Fantasma)"
        
        self.habilidades_juns = [
            "Visión espiritual",
            "Atravesar materia sólida",
            "Enlace astral con Liornet"
        ]

    def describir(self):
        print("\nDESCRIPCIÓN DEL PERSONAJE")
        print(self.descripcion)   
        
        print(f"""
Tipo de personaje: {self.tipo}
Nombre: {self.nombre}
Oficio: {self.oficio}

Equipo especial: {self.equipo_especial}
Vidas: {self.vidas}
Resistencia general: {self.resistencia}

ESTADÍSTICAS: Liornet
Destreza: {self.destreza}
Fuerza: {self.fuerza}
Resistencia física: {self.resistencia_fisica}

HABILIDADES: Liornet
{self.habilidades[0]}
{self.habilidades[1]}
{self.habilidades[2]}

ACOMPAÑANTE
{self.acompañante}

HABILIDADES DE JUNS
{self.habilidades_juns[0]}
{self.habilidades_juns[1]}
{self.habilidades_juns[2]}
""")


class Equipo(Personaje):
    def __init__(self, tipo, nombre, equipo_especial, vidas, resistencia, habilidades, oficio,
                 destreza, fuerza, resistencia_fisica,
                 defensa_armadura, agilidad_armadura,
                 dano_arma):

        super().__init__(tipo, nombre, equipo_especial, vidas, resistencia, habilidades, oficio,
                         destreza, fuerza, resistencia_fisica)
        self.defensa_armadura = defensa_armadura
        self.agilidad_armadura = agilidad_armadura
        self.dano_arma = dano_arma

    def describir_equipo(self):
        print("\nESTADÍSTICAS DEL EQUIPO")
        print(f"""
Armadura:
Defensa: {self.defensa_armadura}
Agilidad: {self.agilidad_armadura}

Arma:
Daño base: {self.dano_arma}
""")
personaje = Equipo(
    tipo="Arquero / Cazador",
    nombre="Liornet",
    equipo_especial="Armadura espectro no muerto (lengedaria), Arco agonia del errante (legendaria)",
    vidas=2,
    resistencia=1000,
    habilidades=["Disparo preciso", "Rastreo avanzado","Enlace Astral"],
    oficio="Cazador",

    destreza=200,
    fuerza=90,
    resistencia_fisica=400,

    defensa_armadura=500,
    agilidad_armadura=1200,
    dano_arma=500
)

personaje.describir()
personaje.describir_equipo()
