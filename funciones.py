# 1. Definición del catálogo de asignaturas (Diccionario global)
asignaturas = {
    'DSY1103': ['Fullstack', 'L4', 7, 42, 12],
    'FPY1101': ['Programación', 'L6', 7, 21, 23],
    'OCY1101': ['CyberSeguridad', 'online', 4, 31, 14],
    'DSY1101': ['Cloud Computing', 'L3', 4, 31, 6],
    'DSY1105': ['Aplicaciones Mobile', 'L9', 5, 15, 21],
    'MDY3131': ['Base de Datos', 'L3', 5, 11, 12]
}

# 2. Funciones requeridas por el ejercicio

def iniciaFuncion(nombre):
    print(f"Inicia la función {nombre}")

def totalAlumnos(codigo):
    iniciaFuncion("totalAlumnos")
    # Suma alumnos diurno (posición 3) + vespertino (posición 4)
    suma = asignaturas[codigo][3] + asignaturas[codigo][4]
    return suma

def totalAsignaturas():
    iniciaFuncion("totalAsignaturas")
    # len() cuenta cuántas claves tiene el diccionario
    return len(asignaturas)

def asignaturasPorSala(sala):
    iniciaFuncion("asignaturasPorSala")
    resultado = []
    # Recorremos el diccionario obteniendo el código y sus datos
    for codigo, datos in asignaturas.items():
        # La sala está en la posición 1
        if datos[1] == sala:
            resultado.append(codigo)
    return resultado

def asignaturasOnline():
    iniciaFuncion("asignaturasOnline")
    resultado = []
    for codigo, datos in asignaturas.items():
        if datos[1] == 'online':
            resultado.append(codigo)
    return resultado

def asignaturasPorHoras(minimo, maximo):
    iniciaFuncion("asignaturasPorHoras")
    resultado = []
    for codigo, datos in asignaturas.items():
        # Las horas están en la posición 2
        if minimo < datos[2] < maximo:
            resultado.append(codigo)
    return resultado

def validacionCodigo(codigo):
    iniciaFuncion("validacionCodigo")
    # Verifica el largo total
    if len(codigo) != 7:
        return False
    
    # Separa las letras y los números usando slices
    letras = codigo[:3]
    numeros = codigo[3:]
    
    # Valida que los primeros 3 sean letras y los últimos 4 sean números
    if letras.isalpha() and numeros.isdigit():
        return True
    else:
        return False

def validacionAsignatura(codigo, horario):
    iniciaFuncion("validacionAsignatura")
    if horario == 'diurno':
        cantidad = asignaturas[codigo][3]
    elif horario == 'vespertino':
        cantidad = asignaturas[codigo][4]
    else:
        return False # Por si el horario ingresado no existe
        
    if cantidad > 15:
        return True
    else:
        return False

def verificaExistencia(codigo):
    iniciaFuncion("verificaExistencia")
    # Retorna True si el código está en las llaves del diccionario, sino False
    return codigo in asignaturas

def obtenerCodigo(nombre):
    iniciaFuncion("obtenerCodigo")
    for codigo, datos in asignaturas.items():
        # El nombre está en la posición 0
        if datos[0] == nombre:
            return codigo
    return False

def conEspacios():
    iniciaFuncion("conEspacios")
    for codigo, datos in asignaturas.items():
        # Verifica si hay un espacio vacío dentro del texto del nombre
        if ' ' in datos[0]:
            print(f"Asignatura con espacio: {codigo} - {datos[0]}")

# Ejemplos de prueba:
print(totalAlumnos('DSY1103'))
print(totalAsignaturas())
print(asignaturasPorSala('L3'))
print(validacionCodigo('DSY1103'))
conEspacios()