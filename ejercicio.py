""""
# Regla de oro: importar ABC y abstractmethod
from abc import ABC, abstractmethod

# 1. Clase Abstracta
class MetodoPago(ABC):
    @abstractmethod
    def procesar_pago(self, cantidad):
        pass


# 2. Clases Hijas
class TarjetaCredito(MetodoPago):
    def __init__(self, numero, cvv):
        self.numero = numero
        self.cvv = cvv

    def procesar_pago(self, cantidad):
        print(f" Procesando pago de ${cantidad} con tarjeta {self.numero} (CVV: {self.cvv})")


class PayPal(MetodoPago):
    def __init__(self, email):
        self.email = email

    def procesar_pago(self, cantidad):
        print(f" Procesando pago de ${cantidad} con cuenta PayPal: {self.email}")


# 3. Función externa para probar
def cobrar(metodo: MetodoPago, monto: float):
    metodo.procesar_pago(monto)


# ------------------ PRUEBA ------------------
if __name__ == "__main__":
    # Crear objetos de distintos métodos de pago
    tarjeta = TarjetaCredito("1234-5678-9876-5432", "123")
    paypal = PayPal("usuario@correo.com")

    # Ejecutar pagos con polimorfismo
    cobrar(tarjeta, 100.50)
    cobrar(paypal, 250.75)
    """
"""
from abc import ABC, abstractmethod
import math

# Clase Abstracta
class Figura(ABC):
    _color_borde = "negro"   # atributo estático protegido

    @abstractmethod
    def calcular_area(self):
        pass

    @abstractmethod
    def calcular_perimetro(self):
        pass


# Clase hija: Rectángulo
class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return self.base * self.altura

    def calcular_perimetro(self):
        return 2 * (self.base + self.altura)

    def __str__(self):
        return (f"Rectángulo(base={self.base}, altura={self.altura}, "
                f"área={self.calcular_area()}, perímetro={self.calcular_perimetro()}, "
                f"color_borde={self._color_borde})")


# Clase hija: Círculo
class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def calcular_area(self):
        return math.pi * (self.radio ** 2)

    def calcular_perimetro(self):
        return 2 * math.pi * self.radio

    def __str__(self):
        return (f"Círculo(radio={self.radio}, "
                f"área={self.calcular_area():.2f}, perímetro={self.calcular_perimetro():.2f}, "
                f"color_borde={self._color_borde})")


# --- Reto ---
rectangulo1 = Rectangulo(4, 6)
circulo1 = Circulo(5)
rectangulo2 = Rectangulo(3, 8)

figuras = [rectangulo1, circulo1, rectangulo2]

# Recorrer lista y mostrar datos
for figura in figuras:
    print(figura)
"""
from abc import ABC, abstractmethod

# Clase Abstracta
class Empleado(ABC):
    def __init__(self, nombre, apellido):
        self._nombre = nombre
        self._apellido = apellido

    @abstractmethod
    def calcular_salario(self):
        pass

    def presentarse(self):
        return f"{self._nombre} {self._apellido}"


# Clase hija: Empleado Fijo
class EmpleadoFijo(Empleado):
    def __init__(self, nombre, apellido, sueldo_mensual):
        super().__init__(nombre, apellido)
        self._sueldo_mensual = sueldo_mensual  # atributo protegido

    def calcular_salario(self):
        return self._sueldo_mensual

    def __str__(self):
        return (f"Empleado Fijo: {self.presentarse()}, "
                f"Sueldo: {self.calcular_salario()}")


# Clase hija: Freelancer
class Freelancer(Empleado):
    def __init__(self, nombre, apellido, horas, tarifa):
        super().__init__(nombre, apellido)
        self._horas = horas        # atributo protegido
        self._tarifa = tarifa      # atributo protegido

    def calcular_salario(self):
        return self._horas * self._tarifa

    def __str__(self):
        return (f"Freelancer: {self.presentarse()}, "
                f"Horas: {self._horas}, Tarifa: {self._tarifa}, "
                f"Sueldo: {self.calcular_salario()}")


# Clase de Gestión: Nómina
class Nomina:
    def __init__(self):
        self.empleados = []

    def agregar_empleado(self, empleado):
        self.empleados.append(empleado)

    def calcular_total(self):
        return sum(emp.calcular_salario() for emp in self.empleados)

    def mostrar_empleados(self):
        for emp in self.empleados:
            print(emp)


# --- DEMO ---
empleado1 = EmpleadoFijo("Ana", "Pérez", 1200)
empleado2 = Freelancer("Luis", "Gómez", 40, 15)
empleado3 = EmpleadoFijo("Carlos", "Ramírez", 1500)

nomina = Nomina()
nomina.agregar_empleado(empleado1)
nomina.agregar_empleado(empleado2)
nomina.agregar_empleado(empleado3)

# Mostrar empleados
nomina.mostrar_empleados()

# Calcular total
print(f"Total a pagar en nómina: {nomina.calcular_total()}")
