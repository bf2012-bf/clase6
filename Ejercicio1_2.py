#num = float(input("Escriba un número: "))
#if num > 0:
#    print(f"El número {num} es positivo")
#else:
#    print(f"El número {num} no es positivo")

#con = input("Escriba la contraseña: ")
#if con == str(123456):
#    print("Acceso concedido")
#else:
#    print("Contraseña erronea")

#num = float(input("Ingrese un número: "))
#if num >= 0:
#    print(f"El número {num} es positivo")
#else:
#    print(f"El número {num} es negativo")

din = float(input("Ingrese el monto: "))
if din > 100:
    tot = din * 0.9
    print(f"El total a pagar es ${tot}")
else:
    print(f"El total a pagar es ${din}")
