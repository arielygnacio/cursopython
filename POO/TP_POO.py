class Cuenta:
    def __init__(self, titular: str, saldo: float, alias: str = None):
        self.__titular = titular
        if saldo < 0:
            raise ValueError('El saldo no puede ser negativo')
        self.__saldo = saldo
        self.__alias = None
        if alias:
            self.alias = alias  # usa el setter para validar

    # --- Titular (solo lectura) ---
    @property
    def titular(self) -> str:
        return self.__titular

    @titular.setter
    def titular(self, titular: str) -> None:
        raise AttributeError('El titular no puede ser modificado')

    # --- Saldo (solo lectura) ---
    @property
    def saldo(self) -> float:
        return self.__saldo

    @saldo.setter
    def saldo(self, saldo: float) -> None:
        raise AttributeError('El saldo no puede ser modificado')

    # --- Alias (lectura y escritura con validación) ---
    @property
    def alias(self) -> str:
        return self.__alias

    @alias.setter
    def alias(self, alias: str) -> None:
        alias = alias.lower().replace(" ", "")  # minúsculas y sin espacios
        if all(c.isalpha() or c == "." for c in alias):
            self.__alias = alias
        else:
            raise ValueError("El alias solo puede contener letras minúsculas y puntos.")

    # --- Métodos de operaciones ---
    def depositar(self, monto: float) -> None:
        if monto <= 0:
            raise ValueError('El monto a depositar debe ser positivo')
        self.__saldo += monto

    def retirar(self, monto: float) -> None:
        if monto <= 0:
            raise ValueError('El monto a retirar debe ser positivo')
        if monto > self.__saldo:
            raise ValueError('Fondos insuficientes')
        self.__saldo -= monto

    def transferir(self, destino: "Cuenta", monto: float) -> None:
        if not isinstance(destino, Cuenta):
            raise TypeError("El destino debe ser una cuenta válida")
        self.retirar(monto)
        destino.depositar(monto)

    def __str__(self):
        return f"Cuenta de {self.__titular} (alias: {self.__alias}), saldo: {self.__saldo:.2f}"


# --- Función auxiliar para pedir alias válido ---
def pedir_alias():
    while True:
        alias = input("Ingrese un alias: ")
        alias_limpio = alias.lower().replace(" ", "")
        if all(c.isalpha() or c == "." for c in alias_limpio):
            return alias_limpio
        else:
            print("⚠️ Alias inválido. Solo se permiten letras minúsculas y puntos.")


# --- Simulación de cajero automático ---
def menu():
    print("=== Creación de cuentas ===")
    # Cuenta 1
    titular1 = input("Ingrese el nombre del titular de la cuenta 1: ")
    saldo1 = float(input("Ingrese el saldo inicial de la cuenta 1: "))
    alias1 = pedir_alias()
    cuenta1 = Cuenta(titular1, saldo1, alias1)

    # Cuenta 2
    titular2 = input("Ingrese el nombre del titular de la cuenta 2: ")
    saldo2 = float(input("Ingrese el saldo inicial de la cuenta 2: "))
    alias2 = pedir_alias()
    cuenta2 = Cuenta(titular2, saldo2, alias2)

    while True:
        print("\n--- Cajero Automático ---")
        print("1. Consultar saldo")
        print("2. Depositar dinero")
        print("3. Retirar dinero")
        print("4. Transferir dinero")
        print("5. Salir")
        opcion = input("Seleccione una opción: ")

        try:
            if opcion == "1":
                print(cuenta1)
            elif opcion == "2":
                monto = float(input("Ingrese monto a depositar: "))
                cuenta1.depositar(monto)
                print("✅ Depósito realizado.")
            elif opcion == "3":
                monto = float(input("Ingrese monto a retirar: "))
                cuenta1.retirar(monto)
                print("✅ Retiro realizado.")
            elif opcion == "4":
                monto = float(input("Ingrese monto a transferir: "))
                cuenta1.transferir(cuenta2, monto)
                print(f"✅ Transferencia realizada a {cuenta2.titular}.")
            elif opcion == "5":
                print("👋 Gracias por usar el cajero. ¡Adiós!")
                break
            else:
                print("⚠️ Opción no válida.")
        except Exception as e:
            print(f"❌ Error: {e}")


if __name__ == "__main__":
    menu()
