# 2. Verificador de Edad y Acceso

# Pide al usuario su año de nacimiento.
# Calcula su edad y muestra si es mayor de edad (18+).
# Si tiene menos de 18, indica cuántos años le faltan para la mayoría de edad.

#añoNacimiento = int(input("Ingrese su año de nacimiento: "))
#añoActual = 2026
#if (añoActual - añoNacimiento) >= 18:
#    print(f"tu edad es: {añoActual - añoNacimiento}, eres mayor de edad.")
#elif (añoActual - añoNacimiento) < 18:
#    print(f"tu edad es: {añoActual - añoNacimiento}, eres menor de edad.")
#else:
#    print(f"Ingrese valores validos")



# 3. Calculadora de Descuentos

# Solicita el precio de un producto y la cantidad comprada.
# Si el total supera los $100, aplica un 15% de descuento.
# Muestra el subtotal, el descuento aplicado y el total final.

#precio = int(input("Ingrese el precio de su producto: "))
#cantidad = int(input("Ingrese la cantidad de producto que desea llevar: "))
#total = precio * cantidad
#descuento = 15
#totalDescuento = total * (descuento / 100)
#if total >= 100:
#    print(f"El precio total de tu compra es de: {total}, por lo que tienes un descuento del {descuento}%, y el precio final es: {total - totalDescuento}")



# 8. Validación de Contraseña
# Define una contraseña en una variable.
# Pide al usuario que la intente adivinar.
# Tienes un máximo de 3 intentos; si falla los 3, bloquea el acceso.

contraseña_guardada = "holamundo1234"
contraseña_ingresada = input("Ingresa la contraseña (Intento 1 de 3):")
if contraseña_ingresada == contraseña_guardada:
    print("Acceso concedido: Contraseña correcta")
else:
    print("Contraseña incorrecta")
    contraseña_ingresada = input("Ingresa la contraseña (Intento 2 de 3):")
    if contraseña_ingresada == contraseña_guardada:
        print("Acceso concedido: Contraseña correcta")
    else:
        print("Contraseña incorrecta")
        contraseña_ingresada = input("Ingresa la contraseña (Intento 3 de 3):")
        if contraseña_ingresada == contraseña_guardada:
            print("Acceso concedido: Contraseña correcta")
        else:
            print("Acceso denegado: Se acabaron tus 3 intentos")