# Paso 1: Definir el valor actual de Euro y Dolar con respecto al Peso Mexicano

tipo_cambio_eur_a_mxn = 23.70 # En un caso realista habría que consumir información actualizada de una BDD o API
tipo_cambio_usd_a_mxn = 20.75 # En un caso realista habría que consumir información actualizada de una BDD o API

# Paso 2: Solicitar al usuario el tipo de conversión (euro a Mex o Dólar a Mex)

tipo_conversion = input("Ingrese la moneda origen para la conversión (EUR/USD): ")

# Paso 3: Solicitar al usuario el monto a convertir

monto_a_convertir = float(input("Ingrese el monto a convertir: "))

# Paso 4: Realizar la conversión utilizando el tipo de cambio correspondiente
# Paso 5: Mostrar el resultado de la conversión al usuario

if tipo_conversion.upper() == "EUR":
    resultado = monto_a_convertir * tipo_cambio_eur_a_mxn
    print("El resultado de la conversión de EUR a MXN es:", resultado)
elif tipo_conversion.upper() == "USD":
    resultado = monto_a_convertir * tipo_cambio_usd_a_mxn
    print("El resultado de la conversión de USD a MXN es:", resultado)
else:
    print("Tipo de conversión no valido")