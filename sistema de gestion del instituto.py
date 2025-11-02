# Este programa gestiona un sistema de calificaciones de un instituto educativo que permite registrar alumnos, materias y notas.
# para luego calcular promedios y condiciones de los alumnos en las materias.
# El programa usa un menú interactivo para que el usuario pueda seleccionar diferentes opciones para gestionar los datos.
# Muestra un mensaje de bienvenida al usuario y solicita que seleccione una opción del menú para continuar.
# Viene con dos materias predefinidas: "Programacion 1" y "Arquitectura de las Computadoras".
# Tanto en la cargga de alumnos como en la de materias, luego de cargar un nuevo elemento, se ordena la lista alfabéticamente.
# En el menu notas, se pueden cargar notas para todos los alumnos en una materia específica 
# o también cargar una nota individual para un alumno en una materia,
# y mostrar promedios y condiciones de los alumnos en las materias.
# Las notas se guardarán en una lista que contiene el nombre del alumno, la materia y la nota obtenida.
# En varias partes del codigo describo que se ajusta el indice, porque el usuario ingresa un número para seleccionar un alumno o materia, pero las listas en Python comienzan en 0,
# y estamos usando un indice para mostar las listas desde el valor 1.
# En la funcion es_nota_valida, se usa un TUPLA de caracteres válidos (dígitos y punto) para validar que la cadena ingresada sea un número válido.
# Exiten filtros para el ingreso de notas, para que el usuario solo pueda ingresar números entre 0 y 10.
# Este programa usa: FUNCIONES, LISTAS, TUPLAS y ORDENAMIENTO.

def bienvenida(): # Muestra un mensaje de bienvenida al usuario
    print("Bienvenido al sistema de gestion del instituto")
    print("Por favor, seleccione una opcion del menu para continuar")

# Menu principal del programa para gestionar alumnos, materias y notas
def menu(alumnos, materias, notas):
    salir = False #
    while salir == False: # El bucle se ejecuta hasta que el usuario decida salir del programa
        print("-----------------------------------")
        print("--        Menu Principal:        --")
        print("--          1. Alumnos           --")
        print("--          2. Materias          --")
        print("--          3. Notas             --")
        print("--          0. Salir             --")
        print("-----------------------------------")
        opcion = input("Seleccione una opcion: ") # Solicita al usuario que ingrese una opción del menú
        if opcion == '0': # Si el usuario selecciona la opción 0, se sale del programa
            print("Saliendo del programa...")
            salir = True # Termina el bucle y finaliza el programa
        if opcion == '1': # Si el usuario selecciona la opción 1, se llama al menú de alumnos
            alumnos = menu_alumnos(alumnos)
        if opcion == '2': # Si el usuario selecciona la opción 2, se llama al menú de materias
            materias = menu_materias(materias)
        if opcion == '3': # Si el usuario selecciona la opción 3, se llama al menú de notas
            notas = menu_notas(alumnos, materias, notas)
    return

def menu_alumnos(alumnos): # Muestra un menú para gestionar alumnos
    salir = False
    while salir == False:
        print("-----------------------------------")
        print("--          Menu Alumnos:        --")
        print("-----------------------------------")
        print("--      1. Mostrar alumnos       --")
        print("--      2. Cargar alumno         --")
        print("--      0. Volver                --")
        print("-----------------------------------")
        opcion = input("Seleccione una opcion: ") # Solicita al usuario que ingrese una opción del menú
        if opcion == '0': # Si el usuario selecciona la opción 0, se sale del menú de alumnos
            salir = True
        if opcion == '1': # Si el usuario selecciona la opción 1, se muestran los alumnos registrados
            if len(alumnos) == 0: # Si no hay alumnos registrados, se muestra un mensaje
                print("No hay alumnos registrados.")
            else:
                for i in range(len(alumnos)):
                    print(" * " + alumnos[i]) # Muestra el nombre del alumno
        if opcion == '2': # Si el usuario selecciona la opción 2, se solicita el nombre de un nuevo alumno
            nombre = (input("Ingrese el nombre del alumno: ")).upper() # Solicita al usuario que ingrese el nombre del alumno y lo convierte a mayúsculas
            if nombre != "": # Si el nombre no está vacío, se agrega a la lista de alumnos
                alumnos.append(nombre) # Agrega el nombre del alumno a la lista
                alumnos = ordenar_alumnos(alumnos)
                print("Alumno cargado.")
            else: # Si el nombre está vacío, se muestra un mensaje de error
                print("Nombre no valido.")
    return alumnos

def ordenar_alumnos(alumnos):
    # Ordena la lista de alumnos alfabéticamente
    if not alumnos: # Si la lista de alumnos está vacía, retorna una lista vacía
        return []
    cantidad = len(alumnos) # Obtiene la cantidad de alumnos
    if cantidad == 1: # Si hay un solo alumno, retorna la lista tal cual
        return alumnos
    for i in range(cantidad): # Recorre la lista de alumnos
        for j in range(i, cantidad-1): # Compara cada alumno con los siguientes
            if alumnos[j] > alumnos[j+1]: # Si el alumno actual es mayor al siguiente, se intercambian
                auxiliar = alumnos[j]
                alumnos[j] = alumnos[j+1]
                alumnos[j+1] = auxiliar
    return (alumnos)

def menu_materias(materias):
    salir = False # Condicion para salir del menú de materias
    while salir == False:
        print("-----------------------------------")
        print("--          Menu Materias:       --")
        print("-----------------------------------")
        print("--      1. Mostrar materias      --")
        print("--      2. Cargar materia        --")
        print("--      0. Volver                --")
        print("-----------------------------------")
        opcion = input("Seleccione una opcion: ")
        if opcion == '0': # Si el usuario selecciona la opción 0, sale del menú de materias
            salir = True
        if opcion == '1': # Si el usuario selecciona la opción 1, muestra las materias registradas
            print("Materias registradas:")
            for i in range(len(materias)): # Recorre la lista de materias
                print(" * " + materias[i]) # Muestra el nombre de la materia
        if opcion == '2': # Si el usuario selecciona la opción 2, solicita el nombre de una nueva materia
            nombre = (input("Ingrese el nombre de la materia: ")).upper() # Solicita al usuario que ingrese el nombre de la materia y lo convierte a mayúsculas
            if nombre != "": # verifica que el nombre no sea nulo
                materias.append(nombre) # Si no lo es agrega el nombre de la materia a la lista
                materias = ordenar_materias(materias)
                print("Materia cargada.")
            else:
                print("Nombre no valido.") # Si el nombre está vacío, se muestra un mensaje de error
    return materias

def ordenar_materias(materias): # Ordena la lista de materias alfabéticamente
    if not materias: # Si la lista de materias está vacía, devuelve una lista vacía
        return []
    for i in range(len(materias)): # Recorre la lista de materias
        for j in range(i, len(materias)-1): # Compara cada materia con las siguientes
            if materias[j] > materias[j+1]: # Si la materia actual es mayor a la siguiente, se intercambian
                auxiliar = materias[j]
                materias[j] = materias[j+1]
                materias[j+1] = auxiliar
    return (materias)


def menu_notas(alumnos, materias, notas): # Muestra un menú para gestionar notas de alumnos en las materias
    salir = False # Condicion para salir del menú de notas
    while salir == False:
        print("--------------------------------------------------------------------")
        print("--                       Menu Notas:                              --")
        print("--------------------------------------------------------------------")
        print("--      1. Mostrar notas                                          --")
        print("--      2. Cargar notas para todos los alumnos en una materia     --")
        print("--      3. Cargar nota individual                                 --")
        print("--      4. Mostrar promedios y condición                          --")
        print("--      0. Volver                                                 --")
        print("--------------------------------------------------------------------")
        opcion = input("Seleccione una opcion: ")
        if opcion == '0': # Si el usuario selecciona la opción 0, sale del menú de notas
            salir = True
        if opcion == '1': # Si el usuario selecciona la opción 1, muestran las notas registradas
            if len(notas) == 0: # Si no hay notas registradas, muestra un mensaje
                print("No hay notas registradas.")
            else: # Si hay notas registradas, las muestra
                for i in range(len(notas)): # Recorre la lista de notas
                    print("Alumno:", notas[i][0], "- Materia:", notas[i][1], "- Nota:", notas[i][2]) # Muestra el alumno (subindice 0), materia (subindice 1) y nota (subindice 2)
        if opcion == '2': # Si el usuario selecciona la opción 2, solicita una materia y cargan las notas para todos los alumnos
            if len(alumnos) == 0 or len(materias) == 0: # Si no hay alumnos o materias registradas, muestra un mensaje
                print("Debe haber al menos un alumno y una materia.")
            else:
                print("Materias:") # Muestra las materias registradas
                for i in range(len(materias)):
                    print(str(i+1) + ". " + materias[i])
                m = int(input("Seleccione materia: ")) - 1 # Solicita al usuario que seleccione una materia y ajusta el índice
                if m >= 0 and m < len(materias): # Si la selección es válida continua
                    materia_seleccionada = materias[m] # Obtiene la materia seleccionada
                    print("Cargando notas para la materia:", materia_seleccionada) # Muestra la materia en la que se cargaran las notas
                    for i in range(len(alumnos)): # Recorre la lista de alumnos
                        alumno = alumnos[i] # Obtiene el nombre del alumno
                        nota_valida = False # Inicializa la variable para validar la nota
                        while nota_valida == False: 
                            nota_ingresada = input("Ingrese nota (0 a 10) para " + alumno + ": ") # Solicita al usuario que ingrese una nota para el alumno
                            if es_nota_valida(nota_ingresada): # Verifica si la nota ingresada es un número entero positivo con la función es_nota_valida
                                nota = convertir_dos_decimales(float(nota_ingresada))
                                if nota >= 0 and nota <= 10: # Verifica que la nota esté en el rango válido
                                    nota_valida = True # Cambia la variable a True para salir del bucle
                                    notas.append((alumno, materia_seleccionada, nota)) # Agrega la nota a la lista de notas
                                else:
                                    print("La nota debe ser un número entre 0 y 10.") # Si la nota no está en el rango válido, muestra un mensaje de error
                            else:
                                print("Ingrese solo números entre 0 y 10.")  # Si la nota ingresada no es un número, muestra un mensaje de error
                    print("Notas cargadas para la materia:", materia_seleccionada) # Muestra un mensaje indicando que las notas fueron cargadas
                else:
                    print("Selección de materia inválida.") # Si la selección de materia no es válida, se muestra un mensaje de error
        if opcion == '3': # Si el usuario selecciona la opción 3, solicita un alumno y una materia para cargar una nota individual
            if len(alumnos) == 0 or len(materias) == 0: # Si no hay alumnos o materias registradas, muestra un mensaje
                print("Debe haber al menos un alumno y una materia.")
            else:
                print("Alumnos:") # Muestra los alumnos registrados
                for i in range(len(alumnos)): # Recorre la lista de alumnos
                    print(str(i+1) + ". " + alumnos[i]) # Muestra los nombres de los alumnos
                a = int(input("Seleccione alumno: ")) - 1 # Solicita al usuario que seleccione un alumno y ajusta el índice
                print("Materias:") # Muestra las materias registradas
                for i in range(len(materias)): # Recorre la lista de materias
                    print(str(i+1) + ". " + materias[i]) # Muestra los nombres de las materias
                m = int(input("Seleccione materia: ")) - 1 # Solicita al usuario que seleccione una materia y ajusta el índice
                if a >= 0 and a < len(alumnos) and m >= 0 and m < len(materias): # Si la selección es válida continua
                    nota_valida = False # Inicializa la variable para validar la nota
                    while nota_valida == False:
                        nota_ingresada = input("Ingrese nota (0 a 10) para " + alumnos[a] + " en " + materias[m] + ": ")
                        if es_nota_valida(nota_ingresada): # Verifica si la nota ingresada es un número entero positivo
                            nota = convertir_dos_decimales(float(nota_ingresada)) # Convierte la nota ingresada a decimales con dos dígitos
                            if nota >= 0 and nota <= 10: # Si la nota está en el rango válido
                                nota_valida = True # Cambia la variable a True para salir del bucle
                                notas.append((alumnos[a], materias[m], nota)) # Agrega la nota a la lista de notas
                                print("Nota cargada.") # Muestra un mensaje indicando que la nota fue cargada
                            else:
                                print("La nota debe ser un número entre 0 y 10.") # Si la nota no está en el rango válido, muestra un mensaje de error
                        else:
                            print("Ingrese solo números entre 0 y 10.") # Si la nota ingresada no es un número, muestra un mensaje de error
                else:
                    print("Selección de alumno o materia inválida.") # Si la selección de alumno o materia no es válida, muestra un mensaje de error
        if opcion == '4':
            if len(materias) == 0:
                print("No hay materias registradas.") # Si no hay materias registradas, muestra un mensaje
            else:
                print("Materias:")
                for i in range(len(materias)): # Recorre la lista de materias
                    print(str(i+1) + ". " + materias[i]) # Muestra los nombres de las materias
                seleccion = int(input("Seleccione la materia: ")) - 1 # Solicita al usuario que seleccione una materia y ajusta el índice
                if seleccion >= 0 and seleccion < len(materias): # Si la selección es válida continua
                    materia_seleccionada = materias[seleccion] # Obtiene la materia seleccionada
                    for j in range(len(alumnos)): # Recorre la lista de alumnos 
                        alumno = alumnos[j] # Obtiene el nombre del alumno
                        suma = 0 # Inicializa la suma de notas
                        cantidad = 0 # Inicializa la cantidad de notas
                        for k in range(len(notas)): # Recorre la lista de notas
                            # Busca las notas del alumno en la materia seleccionada 
                            nota = notas[k] # nota es una lista con (alumno, materia, nota)
                            if nota[0] == alumno and nota[1] == materia_seleccionada: # Si la nota corresponde al alumno y a la materia seleccionada
                                # Suma las notas y cuenta la cantidad
                                suma = suma + nota[2] # Suma la nota a la suma total
                                cantidad = cantidad + 1 # Incrementa la cantidad de notas
                        if cantidad > 0: # Si hay notas registradas, calcula el promedio
                            promedio = suma / cantidad # Calcula el promedio de notas
                            condicion = "Desaprobado" # Inicializa la condición como desaprobado
                            if promedio >= 7: # Si el promedio es mayor o igual a 7, la condición es promocionado
                                condicion = "Promocionado"
                            if promedio >= 4 and promedio < 7: # Si el promedio es mayor o igual a 4 y menor a 7, la condición es regular
                                condicion = "Regular"
                            print(alumno + " - Promedio: " + str(promedio) + " - " + condicion) # Muestra el nombre del alumno, el promedio y la condición
                        else:
                            print(alumno + " - Sin notas en " + materia_seleccionada) # Si no hay notas registradas, muestra un mensaje indicando que no tiene notas en la materia seleccionada
                else:
                    print("Opción inválida.") # Si la selección de materia no es válida, muestra un mensaje de error
    return notas



def es_nota_valida(cadena): # Verifica si una cadena representa una nota numérica válida entre 0 y 10.  
# True si la nota es válida, False en caso contrario.
    numeros = ('0', '1', '2', '3', '4', '5', '6', '7', '8', '9','.') # Tupla de caracteres válidos (dígitos)
    if len(cadena) == 0: # Si la cadena está vacía, no es una nota válida.
        return False
    puntos_decimales = 0 # Contador de puntos decimales en la cadena.
    
    for caracter in cadena: # Recorre cada caracter de la cadena para validarlo.
        # Verifica si el caracter es un dígito o un punto.
        # Si no lo es, la cadena no es un número válido.
        if not (caracter in numeros):
          return False
    
        if caracter == ".": # Cuenta la cantidad de puntos decimales.
            puntos_decimales = puntos_decimales + 1

    if puntos_decimales > 1 or cadena == ".": # Una nota no puede tener más de un punto decimal o ser solo un punto.
        return False

    # Si la cadena pasó las validaciones, convierte a un número decimal.
    nota = float(cadena)

    if nota >= 0 and nota <= 10: # Finalmente, verifica si el número está en el rango permitido [0, 10].
        return True
    else:
        return False

def convertir_dos_decimales(numero): # Convierte el número ingresado en un numero con dos decimales.
    numero = numero * 100 # Multiplica el número por 100 para desplazar la coma decimal dos posiciones.
    numero = int(numero) # Extrae la parte entera del número.
    numero = numero / 100.0 # Divide por 100 para volver a la escala original.
    return (numero) # Retorna el número formateado a dos decimales como cadena.

# Programa principal
alumnos = [] # Lista de alumnos vacía
materias = ["PROGRAMACION 1", "ARQUITECTURA DE LAS COMPUTADORAS"] # Lista de materias predefinidas
notas = [] # Lista de notas vacía

bienvenida()
menu(alumnos, materias, notas)