#Miguel Frias C.I: 32.896.578

print("Calculadora simple")

print("Opcion 1 Suma (+) ")
print("Opcion 2 Resta (-) ")
print("Opcion 3 Multiplicacion (*) ")
print("Opcion 4 Division (/) ")
print("Opcion 5 Salir ")

Opcion = int(input("Por favor, indique el numero de la opcion a elegir "))

if Opcion == 1:
	Num1 = int(input("Eliga el primer numero a sumar "))
	Num2 = int(input("Eliga el segundo numero a sumar "))
	Resultado = Num1 + Num2
	print("El resultado de la suma es ", Resultado)

elif Opcion == 2:
	Num1 = int(input("Elija el primer numero a restar "))
	Num2 = int(input("Elija el segundo numero que restara "))
	Resultado = Num1 - Num2
	print("El resultado de la resta es ", Resultado)

elif Opcion == 3:
	Num1 = int(input("Elija el primer numero a multiplicar "))
	Num2 = int(input("Elija el segundo numero a multiplicar "))
	Resultado = Num1 * Num2
	print("El resultado de la multiplicacion es ", Resultado)

elif Opcion == 4:
	Num1 = int(input("Elija el primer numero a dividir "))
	Num2 = int(input("Elija el segundo numero que dividira "))
	Resultado = Num1 / Num2
	print("El resultado de la division es ", Resultado)

elif Opcion == 5:
	input('Presione enter para salir ')
else:
	print("opcion no valida")
