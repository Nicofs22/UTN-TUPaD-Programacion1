# Ejercicio 1

print("Hola mundo!")

# Ejercicio 2

nombre = input("Ingrese su nombre: ")

print(f"Hola {nombre}")

# Ejercicio 3 

nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
edad = input("Ingrese su edad: ")
residencia = input("Ingrese su lugar de residencia: ")

print(f"Soy {nombre} {apellido}, tengo {edad} años y vivo en {residencia} ")

# Ejercicio 4

pi= 3.14
radio= int (input("Ingrese radio del círculo: "))

area= radio * radio * pi
perimetro= 2 * radio * pi

print(f"El area del circulo es {area} y su perimetro es {perimetro}")

# Ejercicio 5

segundos= int (input("Ingrese la cantidad de segundos para convertir en horas: "))
eq_hora= segundos / 3600

print(f"La cantidad de segundos ingresados equivale a {eq_hora} horas ")

# Ejercicio 6 

numero= int (input("Ingrese un número: "))
print(f"La tabla del {numero} es: {numero}, {numero*2}, {numero*3}, {numero*4}, {numero*5}, {numero*6}, {numero*7}, {numero*8} {numero*9} y {numero*10}")


# Ejercicio 7 

num1= int(input("Ingrese un número distinto del 0: "))
num2= int(input("Ingrese otro número distinto del 0: "))

suma= num1 + num2
resta= num1 - num2
multiplicacion= num1 * num2
division= num1 / num2

print(f"La suma de los numero es {suma}, su resta es {resta}, su multiplicación es {multiplicacion} y su division es {division}")

#Ejercicio 8 

altura= float (input("Ingrese su altura: "))
peso= float (input("Ingrese su peso: "))
indice_masa= peso / (altura * 2)

print(f"Su indice de masa corporal es {indice_masa}")

# Ejercicio 9 

temp_Celsius= float (input("Ingrese el valor de temperatura en Celsius: "))
temp_Far= (9/5 * temp_Celsius) + 32

print(f"La temperatura ingrasada es equivalente a {temp_Far} en Farenheit")

# Ejercicio 10 

num1= int(input("Ingrese el primer número: "))
num2= int(input("Ingrese el segundo número: "))
num3= int(input("Ingrese el tercer número: "))

promedio= round((num1 + num2 + num3) / 3 ,2)

print(f"El promedio de los números ingresados es {promedio}")
