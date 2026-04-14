# Lucia Ramos
# Ejercicio 8

cantidad = float(input("¿Cantidad a invertir?"))
intereses = float(input("¿Interes porcentual anual?"))
años = int(input("¿Años?"))
print("Capital final: "+ str(round(cantidad * (intereses /100+1)**años, 2)))