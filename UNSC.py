class MiembroEjercito:
    """Clase base con atributos comunes a todos los miembros."""

    def __init__(self, rango, num_identificacion, nombre, peloton, tiempo_minimo_cargo_anios):
        self.rango = rango
        self.num_identificacion = num_identificacion
        self.nombre = nombre
        self.peloton = peloton
        self.tiempo_minimo_cargo_anios = tiempo_minimo_cargo_anios

    def __str__(self):
        """Método para mostrar los detalles comunes del miembro."""
        return (
            f"--- {self.rango} ---\n"
            f"Nombre: {self.nombre}\n"
            f"Identificación: {self.num_identificacion}\n"
            f"Pelotón: {self.peloton}\n"
            f"Tiempo Mínimo en Cargo (Ascenso): {self.tiempo_minimo_cargo_anios} años\n"
        )


class SoldadoRaso(MiembroEjercito):
    """Clase para Soldados Rasos con atributos de alias y tiempo de servicio."""

    TIEMPO_MINIMO_CARGO = 3 

    def __init__(self, num_identificacion, nombre, peloton, alias, tiempo_servicio_anios):
        super().__init__("Soldado Raso", num_identificacion, nombre, peloton, self.TIEMPO_MINIMO_CARGO)
        
        self.alias = alias
        self.tiempo_servicio_anios = tiempo_servicio_anios 

    def __str__(self):
        base_info = super().__str__()
        return (
            base_info +
            f"Alias: {self.alias}\n"
            f"Tiempo de Servicio Total: {self.tiempo_servicio_anios} años\n"
        )

class Cabo(MiembroEjercito):
    """Clase para Cabos con atributo de tiempo de servicio prestado."""

    TIEMPO_MINIMO_CARGO = 4 

    def __init__(self, num_identificacion, nombre, peloton, tiempo_servicio_prestado):
        super().__init__("Cabo", num_identificacion, nombre, peloton, self.TIEMPO_MINIMO_CARGO)
        self.tiempo_servicio_prestado = tiempo_servicio_prestado 

    def __str__(self):
        base_info = super().__str__()
        return (
            base_info +
            f"Tiempo de Servicio Prestado: {self.tiempo_servicio_prestado} años\n"
        )

class Sargento(MiembroEjercito):
    """Clase para Sargentos, a cargo de un pelotón."""

    TIEMPO_MINIMO_CARGO = 5 

    def __init__(self, num_identificacion, nombre, peloton):
        super().__init__("Sargento", num_identificacion, nombre, peloton, self.TIEMPO_MINIMO_CARGO)
        self.peloton_a_cargo = peloton 

    def __str__(self):
        base_info = super().__str__()
        return (
            base_info +
            f"Responsabilidad: A cargo del pelotón {self.peloton_a_cargo}\n"
        )

class Teniente(MiembroEjercito):
    """Clase para Tenientes con el número de oficiales a su cargo."""

    # Tiempo Mínimo sugerido para Teniente antes de poder ascender a General
    TIEMPO_MINIMO_CARGO = 5 

    def __init__(self, num_identificacion, nombre, peloton, num_oficiales_a_cargo):
        super().__init__("Teniente", num_identificacion, nombre, peloton, self.TIEMPO_MINIMO_CARGO)
        self.num_oficiales_a_cargo = num_oficiales_a_cargo

    def __str__(self):
        base_info = super().__str__()
        return (
            base_info +
            f"Oficiales a Cargo: {self.num_oficiales_a_cargo}\n"
        )

class General(MiembroEjercito):
    """Clase para Generales con el batallón a su cargo."""

    TIEMPO_MINIMO_CARGO = 4 

    def __init__(self, num_identificacion, nombre, peloton, batallon_a_cargo):
        super().__init__("General", num_identificacion, nombre, peloton, self.TIEMPO_MINIMO_CARGO)
        self.batallon_a_cargo = batallon_a_cargo

    def __str__(self):
        base_info = super().__str__()
        return (
            base_info +
            f"Batallón a Cargo: {self.batallon_a_cargo}\n"
        )



def crear_ejercito():
    """Función para crear y mostrar los 5 miembros del ejército."""
    print(" Creando los 5 miembros del ejército...\n")


    miembro1 = SoldadoRaso(
        num_identificacion="SR117",
        nombre="Jhon",
        peloton="Pelotón Alpha",
        alias="Sierra117",
        tiempo_servicio_anios=2
    )


    miembro2 = Cabo(
        num_identificacion="C002",
        nombre="Martin",
        peloton="Pelotón Bravo",
        tiempo_servicio_prestado=5
    )

    miembro3 = Sargento(
        num_identificacion="S003",
        nombre="Jhonson",
        peloton="Pelotón Charlie" 
    )

    miembro4 = Teniente(
        num_identificacion="T004",
        nombre="Miranda",
        peloton="Pelotón Amber",
        num_oficiales_a_cargo=12
    )
    
    miembro5 = General(
        num_identificacion="G005",
        nombre="Keyes",
        peloton="Cuartel General",
        batallon_a_cargo="Batallón Autumm"
    )

    ejercito = [miembro1, miembro2, miembro3, miembro4, miembro5]

    print(" Información de los Miembros del Ejército:\n")
    for miembro in ejercito:
        print(miembro)
        print("---------------------------------")

crear_ejercito()