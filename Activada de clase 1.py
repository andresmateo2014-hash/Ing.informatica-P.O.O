class Empleado:
    def __init__(self, nombre: str, rol: str, id_empleado: int = 0):
        self.id_empleado = id_empleado
        self.rol = rol
        self.nombre = nombre
        self.salario_base = 1500000
    
    def __str__(self):
        return (f"ID: {self.id_empleado}, Nombre: {self.nombre}, Rol: {self.rol}, "
                f"Salario Estimado: {self.salario_base} MLV")

class Gerente(Empleado):
    def __init__(self, nombre: str, id_empleado: int = 101):
        super().__init__(nombre=nombre, rol="Gerente", id_empleado=id_empleado)
        self.salario_base = 3500000

class EmpleadoOrdinario(Empleado):
    def __init__(self, nombre: str, horas_trabajo: int, id_empleado: int = 201):
        super().__init__(nombre=nombre, rol="Empleado Ordinario", id_empleado=id_empleado)
        self.horas_trabajo = horas_trabajo
        self.salario_base = 20000000
    
    def __str__(self):
        return (f"ID: {self.id_empleado}, Nombre: {self.nombre}, Rol: {self.rol}, "
                f"Salario Estimado: {self.salario_base} MLV, Horas de Trabajo: {self.horas_trabajo}")

empleado_ejemplo = Empleado(id_empleado=10, rol="Rol", nombre="Nombre")
gerente_ejemplo = Gerente(nombre="Jefe G.", id_empleado=10)
emp_ord_ejemplo = EmpleadoOrdinario(nombre="Trabajador E.", horas_trabajo=40, id_empleado=20)

print("--- Datos de la Pizarra Representados ---")
print(f"**Empleado (Base/Genérico):**")
print(empleado_ejemplo)
print("-" * 35)

print(f"**Gerente (>= 3.5 MLV):**")
print(gerente_ejemplo)
print("-" * 35)

print(f"**Empleado Ordinario (>= 2 MLV):**")
print(emp_ord_ejemplo)
