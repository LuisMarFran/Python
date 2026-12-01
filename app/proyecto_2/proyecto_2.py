print("=========================================\n   CALCULADORA DE COMISIONES (13%)    \n=========================================\n")
nombre_vendedor = input("Ingresa el nombre del vendedor: ")
ventas_texto = input("Ingresa el monto de ventas del vendedor: ")
ventas_numero = float(ventas_texto)
porcentaje_comision = 17
comision = ventas_numero * (porcentaje_comision / 100)
print("\nCalculando la comisión...\n")
print(f"El vendedor {nombre_vendedor} tiene una comisión de ${comision:.2f} por sus ventas de ${ventas_numero:.2f}.")
