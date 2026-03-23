print("bienvenido a mi calculadora")

num1 = float(input("Ingresa el primer número: "))
num2 = float(input("Ingresa el segundo número: "))

print("Selecciona una operación:")
print("1. Suma")
print("2. Resta")
print("3. Multiplicación")
print("4. División")

opcion = input("Opción: ")
if opcion == "1":
    resultado = num1 + num2
    print(f"Resultado: {resultado}")

elif opcion == "2":
    resultado = num1 - num2
    print(f"Resultado: {resultado}")

elif opcion == "3":
    resultado = num1 * num2
    print(f"Resultado: {resultado}")

elif opcion == "4":
    if num2 == 0:
        print("No se puede dividir por cero")
    else:
        resultado = num1 / num2
        print(f"Resultado: {resultado}")

else:
    print("Opción no válida")
