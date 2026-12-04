# Condicionales

## IF - ELSE
# Incluir la variable num en la impresión con interpolación

#num = 15
#if num > 20:
#   print("Número mayor a 20")
#else:
#   print("Número menor a 20")
#'''
#La variable num es menor a 20, por lo que el bloque de código de else será ejecutado.
#Es decir que vamos a imprimir "Número menor a 20"
#'''

# CONDICION IF - EFIL -ELSE
# calificaciones:
# ingresar uuna calicifacion y comprobar si es:
# sobresaliente > 6 
# aprobado > 4
# reprobado < 4
nota = float(input("Ingrese su nota: "))
if nota <= 7 and nota >= 6:
   print("Sobresaliente!")
elif nota >= 4.0:
   print("Aprobado")
else:
   print("Reprobado")
'''
A pesar de que num es mayor que 50 y 100, la primera condicional que se cumpla es la única que se ejecutará.
Es por eso que solo imprimirá: "Número mayor a 50"
'''
#if num < 60:
#   print("Número menor a 50")

#No se cumple con la condicional, por lo que no se ejecuta el bloque de código