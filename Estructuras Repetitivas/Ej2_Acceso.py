
intentos = 1
login = False

while intentos <= 3 and not login:
    user = input("Nombre de usuario: ")
    password = input("Ingrese su contraseña: ")

    if user == "alumno" and password == "python123":
        login = True
        print("Accesso Confirmado\n")

        while True:
            print("Menu interactivo ")
            print("1 - Ver estado de inscripción")
            print("2 - Cambiar clave")
            print("3 - Mostrar mensaje Motivacional")
            print("4 - Salir")

            eleccion = input("¿Qué desea hacer? ")

            while not eleccion.isdigit() or int(eleccion) not in range(1, 5):
                print("Seleccione una de las opciones disponibles.")
                eleccion = input("¿Qué desea hacer? ")

            eleccion = int(eleccion)

            if eleccion == 1:
                print("Inscripto\n")

            elif eleccion == 2:
                contraseña_cambiada = False
                while not contraseña_cambiada:
                    contraseña = input("Elija una nueva contraseña: ")

                    while len(contraseña) < 6:
                        contraseña = input("La contraseña debe ser mayor a 6 caracteres: ")

                    confirmacion_contraseña = input("Por favor confirme la contraseña: ")

                    if contraseña == confirmacion_contraseña:
                        print("Su contraseña ha sido cambiada\n")
                        contraseña_cambiada = True
                    else:
                        print("Las contraseñas no coinciden \n")

            elif eleccion == 3:               
                print("No hace falta que hoy sea perfecto, alcanza con que des un paso más que ayer.\n")

    else:
        print(f"Itento: {intentos} / 3 - Usuario: {user}\n Clave: {password}\n Error: credenciales invalidas")

    intentos = intentos + 1

if not login:
    print("EL máximo es de tres intentos, cuenta bloqueada")