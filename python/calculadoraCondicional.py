print("=====================================================")
print("     Bienvenido a mi calculadora                     ")
print("=====================================================")
while True:
    print("")
    print("¿Que operación eliges?")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicación")
    print("4. Divición")
    print("5. Salir") 
    
    opcion = input("elige uan opción: ")
    if opcion == "1":
        n1 =input("Ingresa el primer número: ")
        n1 =int(n1)
        n2 =input("Ingresa el segundo número: ")
        n2 =int(n2)
        print("El resultado de la suma es:",n1+n2)

    elif opcion == "2":
        n1 =input("Ingresa el primer número: ")
        n1 =int(n1)
        n2 =input("Ingresa el segundo número: ")
        n2 =int(n2)
        print("El resultado de la resta es:",n1-n2) 
    elif opcion =="3":

        n1 =input("Ingresa el primer número: ")
        n1 =int(n1)
        n2 =input("Ingresa el segundo número: ")
        n2 =int(n2)
        print("El resultado de la multiplicación es:",n1*n2)
    elif opcion == "4":
        n1 =input("Ingresa el primer número: ")
        n1 =int(n1)
        n2 =input("Ingresa el segundo número: ")
        n2 =int(n2)
        print("El resultado de la divición es:",n1/n2) 
    elif opcion == "5": 
        print("!Gracias por usar nuestra calculadora")
        break 

    else:
        print("Opción incorrecta. Intenta otas ves.")

print("=====================================================")
print("                   ¡Hasta pronto!                    ")
print("=====================================================")
        