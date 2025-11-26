class Vehiculo:
    def __init__(self, marca, modelo, año, velocidad=0):
        self.marca = marca
        self.modelo = modelo
        self.año = año
        self.velocidad = velocidad
    def acelerar(self):
        pass
    def frenar(self):
        self.velocidad = max(0, self.velocidad - 10)  
        print(f"Velocidad de {self.modelo}: {self.velocidad} km/h")
    def mostrar_info(self):
        print(f"Marca: {self.marca}, Modelo: {self.modelo}, Año: {self.año}, Velocidad: {self.velocidad} km/h")
class Carro(Vehiculo):
    def __init__(self, marca, modelo, año, num_puertas, velocidad=0):
        super().__init__(marca, modelo, año, velocidad)
        self.num_puertas = num_puertas
    def acelerar(self):
        self.velocidad += 15
        print(f"Velocidad de {self.modelo}: {self.velocidad} km/h")
    def mostrar_info(self):
        super().mostrar_info()
        print(f"Número de puertas: {self.num_puertas}")
class Moto(Vehiculo):
    def __init__(self, marca, modelo, año, cilindraje, velocidad=0):
        super().__init__(marca, modelo, año, velocidad)
        self.cilindraje = cilindraje
    def acelerar(self):
        self.velocidad += 20
        print(f"Velocidad1
         de {self.modelo}: {self.velocidad} km/h")
    def mostrar_info(self):
        super().mostrar_info()
        print(f"Cilindraje: {self.cilindraje} cc")
class Bicicleta(Vehiculo):
    def __init__(self, marca, modelo, año, tipo, velocidad=0):
        super().__init__(marca, modelo, año, velocidad)
        self.tipo = tipo
    def acelerar(self):
        self.velocidad += 5
        print(f"Velocidad de {self.modelo}: {self.velocidad} km/h")
    def mostrar_info(self):
        super().mostrar_info()
        print(f"Tipo de bicicleta: {self.tipo}")
carro1 = Carro("Toyota", "Corolla", 2020, 4)
carro2 = Carro("Honda", "Civic", 2021, 4)

moto1 = Moto("Harley Davidson", "Sportster", 2022, 1200)
moto2 = Moto("Yamaha", "MT-07", 2023, 689)

bici1 = Bicicleta("Giant", "XTC", 2023, "Montaña")
bici2 = Bicicleta("Specialized", "Allez", 2023, "Urbana")

carros = [carro1, carro2]
motos = [moto1, moto2]
bicicletas = [bici1, bici2]

def elegir_vehiculo(categorias):
    print("Elige un vehículo de la categoría:")
    for i, vehiculo in enumerate(categorias):
        print(f"{i + 1}. {vehiculo.modelo} ({vehiculo.marca})")
    
    while True:
        try:
            eleccion = int(input(f"Ingresa el número del vehículo que deseas elegir (1-{len(categorias)}): "))
            if 1 <= eleccion <= len(categorias):
                return categorias[eleccion - 1]
            else:
                print("Número inválido. Intenta de nuevo.")
        except ValueError:
            print("Por favor, ingresa un número válido.")

print("\n--- Elige un vehículo de la categoría 'Carros' ---")
carro_elegido = elegir_vehiculo(carros)

print("\n--- Elige un vehículo de la categoría 'Motos' ---")
moto_elegida = elegir_vehiculo(motos)

print("\n--- Elige un vehículo de la categoría 'Bicicletas' ---")
bici_elegida = elegir_vehiculo(bicicletas)

print("\n--- Información de los vehículos elegidos ---")
carro_elegido.mostrar_info()
print("-" * 40)
moto_elegida.mostrar_info()
print("-" * 40)
bici_elegida.mostrar_info()
print("-" * 40)

print("\n--- Simulando acciones de acelerar y frenar ---")
carro_elegido.acelerar()
carro_elegido.frenar()
print("-" * 40)

moto_elegida.acelerar()
moto_elegida.frenar()
print("-" * 40)

bici_elegida.acelerar()
bici_elegida.frenar()
print("-" * 40)
