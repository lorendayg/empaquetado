config_base = {
    "host": "localhost",
    "port": 3306,
    "debug": False
}

config_desarrollo = {
    "debug": True,
    "log_level": "verbose"
}

config_produccion = {
    "host": "192.168.1.10",
    "log_level": "error"
}

# Configuracion final desarrollo
config_final_dev = {**config_base, **config_desarrollo}

# Config final producción
config_final_prod = {**config_base, **config_produccion}

print("Config desarrollo:")
print(config_final_dev)

print("\nConfig producción:")
print(config_final_prod)

# Función conectar normal
def conectar(host, port, debug, log_level="info"):
    print("\nConectando...")
    print("Host:", host)
    print("Port:", port)
    print("Debug:", debug)
    print("Log level:", log_level)

# Llamada usando unpacking con **
conectar(**config_final_dev)
conectar(**config_final_prod)
def conectar(**kwargs):
    print("\nConectando con kwargs...")
    print(kwargs)

# Ahora acepta cualquier diccionario
conectar(**config_final_dev)
conectar(**config_final_prod)
