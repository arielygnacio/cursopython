# Crear una clase llamada cuenta que tenga los siguentes atributos:
# Titular (que es una persona)
# Saldo (puede tener decimales)
#
# Controlar que el saldo no pueda empezar en negativo
#
# Crear properties para:
# - Titular (no puede ser modificado despues de creado)
# - Saldo (solo puede modificarse mediante deposito y retiros)
#
# Agregar metodos:
# - depositar: no tiene que poder depositar negativos
# - retirar: no puede retirar mas de lo que tiene

class Cuenta:
    def __init__(self, titular: str, saldo: float):
        if saldo < 0:
            raise ValueError("El saldo inicial no puede ser negativo.")
        self._titular = titular
        self._saldo = saldo

    @property
    def titular(self):
        return self._titular

    @property
    def saldo(self):
        return self._saldo

    def depositar(self, monto: float):
        if monto <= 0:
            raise ValueError("El depósito debe ser mayor que cero.")
        self._saldo += monto

    def retirar(self, monto: float):
        if monto <= 0:
            raise ValueError("El retiro debe ser mayor que cero.")
        if monto > self._saldo:
            raise ValueError("Fondos insuficientes.")
        self._saldo -= monto

    def mostrar(self):
        print(f"Titular: {self._titular}, Saldo: {self._saldo}")



if __name__ == "__main__":
    titular = input("Ingrese el nombre del titular: ")
    saldo_inicial = float(input("Ingrese el saldo inicial: "))
    cuenta = Cuenta(titular, saldo_inicial)
    while True:
        print("\n--- Menú ---")
        print("1. Mostrar cuenta")
        print("2. Depositar")
        print("3. Retirar")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        try:
            if opcion == "1":
                cuenta.mostrar()
            elif opcion == "2":
                monto = float(input("Monto a depositar: "))
                cuenta.depositar(monto)
                print("Depósito realizado con éxito.")
            elif opcion == "3":
                monto = float(input("Monto a retirar: "))
                cuenta.retirar(monto)
                print("Retiro realizado con éxito.")
            elif opcion == "4":
                print("Saliendo del programa...")
                break
            else:
                print("Opción no válida.")
        except ValueError as e:
            print(f"Error: {e}")


