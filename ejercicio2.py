transacciones = [
    ("2024-01-10", "Ana", "deposito", 5000, "MXN"),
    ("2024-01-12", "Luis", "retiro", 1500, "MXN"),
    ("2024-01-15", "Ana", "retiro", 2000, "MXN"),
    ("2024-01-18", "Carlos", "deposito", 7000, "MXN")
]

balances = {}

# Unpacking  en el for (como pide el ejercicio)
for fecha, cliente, tipo, monto, moneda in transacciones:

    # Si el cliente no existe aún, lo iniciamos
    if cliente not in balances:
        balances[cliente] = 0

    # Depósitos suman, retiros restan
    if tipo == "deposito":
        balances[cliente] += monto
    elif tipo == "retiro":
        balances[cliente] -= monto

print("Balances finales:")
print(balances)

#  cliente con mayor balance 
mayor_balance = max(balances.items(), key=lambda item: item[1])
cliente_ganador, balance_ganador = mayor_balance  # unpacking

print("\nCliente con mayor balance:")
print(cliente_ganador, balance_ganador)
