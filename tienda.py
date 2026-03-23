print("Bienvenido a la tienda")

dinero = int(input("¿Cuánto dinero tienes? "))

precio_dulce = 350
cantidad = dinero // precio_dulce

if cantidad == 0:
    print("No tienes dinero suficiente")
else:
    vuelto = dinero - (cantidad * precio_dulce)
    print(f"Te alcanzan para {cantidad} dulces")
    print(f"Tu vuelto es: {vuelto}")
