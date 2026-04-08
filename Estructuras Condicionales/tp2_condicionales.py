# Ejerciccio 1

edad= int (input("ingrese su edad: "))

if edad > 18:
    print("Es mayor de edad")

# Ejercicio 2

nota= float(input("Ingrese la nota obtenida: "))
if nota >= 6:
    print("Está aprobado")
else:
    print("Está desaprobado")


# Ejercicio 3

num_par= int (input("Ingrese un número par: "))
if num_par % 2 == 0:
    print("Ha ingresado un número par")
else:
    print("Por favor ingrese un número par")

# Ejercicio 4

edad= int (input("Ingrese su edad: "))

if edad < 12:
    print("Pertenece a la categoria niño")
elif edad >=12 and edad < 18:
    print("Pertenece a la categoria adolescente")
elif edad >= 18 and edad < 30:
    print("Pertenece a la categoria adulto joven ")
else:
    print("Pertenece a la categoria adulto")

# Ejercicio 5

contraseña= input("Ingrese su contraseña: ")
if len(contraseña)>=8 and len(contraseña)<=14:
    print("Su contraseña es válida")
else:
    print("La contraseña debe tener entre 8 y 14 caracteres")

# Ejercicio 6

consumo= int (input("Ingrese la cantidad de consumo mensual en kWh: "))

if consumo < 150:
    print("Pertenece a la categoria de consumo bajo")
elif consumo >=150 and consumo <= 300:
    print("Pertenece a la categoria de consumo medio")
elif consumo > 300:
    print("Pertenece a la categoria de consumo alto ")
    if consumo > 500:
        print("Considere medidas de ahorro energético")


# Ejercicio 7

texto= input("Ingrese una palabra o frase: ")

if texto[-1] in "aeiou" or texto[-1] in "AEIOU":
    print(f"{texto}!")
else:
    print(texto)


# Ejercicio 8

nombre= input("Ingrese su nombre: " )
print("1. Si quiere su nombre en mayúsculas.\n2. Si quiere su nombre en minúsculas.\n3. Si quiere que su nombre comienze con mayúscula ")
opcion= int (input("¿Qué número de opción desea? "))

if opcion==1:
    print(nombre.upper())
elif opcion==2:
    print(nombre.lower())
else:
    print(nombre.title())

# Ejercicio 9

magnitud=float(input("Ingrese la magnitud registrada: "))

if magnitud < 3:
    print("Pertenece a la categoria muy leve")
elif magnitud >=3 and magnitud < 4:
    print("Pertenece a la categoria leve")
elif magnitud >= 4 and magnitud < 5:
    print("Pertenece a la categoria moderado")
elif magnitud >= 5 and magnitud < 6:
    print("Pertenece a la categoria fuerte ")
elif magnitud >= 6 and magnitud < 7:
    print("Pertenece a la categoria muy fuerte ")
else:
    print("Pertenece a la categoria extremo")

# Ejercicio 10

hemisferio=input("Ingrese su hemisferio(N/S) ")
mes=input("¿Qué mes es? ")
dia= int(input("¿Qué número de día es? "))

if hemisferio=="N":
    if (mes=="diciembre" and dia>=21) or mes in ["enero","febrero"] or (mes=="marzo" and dia<=20) :
        print("Es invierno")
    elif (mes=="marzo" and dia>=21) or mes in ["abril","mayo"] or (mes=="junio" and dia<=20) :
        print("Es primavera")
    elif (mes=="junio" and dia>=21) or mes in ["julio","agosto"] or (mes=="septiembre" and dia<=20) :
        print("Es verano")
    elif (mes=="septiembre" and dia>=21) or mes in ["octubre","noviembre"] or (mes=="diciembre" and dia<=20) :
        print("Es otoño")

if hemisferio=="S":
    if (mes=="diciembre" and dia>=21) or mes in ["enero","febrero"] or (mes=="marzo" and dia<=20) :
        print("Es verano")
    elif (mes=="marzo" and dia>=21) or mes in ["abril","mayo"] or (mes=="junio" and dia<=20) :
        print("Es otoño")
    elif (mes=="junio" and dia>=21) or mes in ["julio","agosto"] or (mes=="septiembre" and dia<=20) :
        print("Es invierno")
    elif (mes=="septiembre" and dia>=21) or mes in ["octubre","noviembre"] or (mes=="diciembre" and dia<=20) :
        print("Es primavera")