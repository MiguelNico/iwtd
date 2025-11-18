## DELETE
""" del persona["correo"]
persona.pop("edad") """
## UPDATE
""" persona["edad"] = 42
 """
##KEYS
""" for clave in persona.key():
    print(clave) """

##VALUES
""" for valores in persona.values():
    print(valores) """

## KEYS and VALUES
""" for clave,valor in persona.items():
    print(clave,valor) """

##Diccionario in Diccionario
""" empleado = {
    "nombre" : "Marco",
    "direccion" : {
        "casa": "yes",
        "zip": "no"
    }
} """

persona = {
    "nombre" :"Miguel",
    "edad" :28,
    "correo" : "melavpm@yes.com",
    "telefono" : 77676767
    }

""" print(persona.get("modulo","El elemento no existe")) """
""" 
persona["edad"] = 21
persona["promedio"] = 98

print(persona) """

""" curso = {
    "materia": "Matematicas",
    "profesor":"Luis",
    "horario":"10:00"
}

del curso["profesor"]
horario = curso.pop("horario")

print(curso)
print("Profesor eliminado:", horario) """

inventario = {
    "frutas": {
         "manzanas":10,
         "naranjas":6,
         "platanos":8
    }
}

""" for nombre in inventario["frutas"]:
    print(nombre)

for value in inventario["frutas"].values():
    print(value)

for nombre, cantidad in inventario["frutas"].items():
    print(nombre, cantidad) """

##EJERCICIO 6
""" 
alumno = {
    "nombre": "Carlos",
    "edad":19,
    "notas": {
        "matematicas": 85,
        "fisica": 90,
        "quimica": 78
    }
}

print("La nota de fisica del alumno es: ", alumno["notas"]["fisica"])

for materia, nota in alumno["notas"].items():
    print(materia, nota) """
## EJERCICIO 7

empleado = {
    "nombre": "Luis",
    "puesto": "Ingeniero",
    "salario": 1500,   
}

""" empleado["salario"] = 1700
empleado["departamento"] = "IT"

print(empleado)

for clave, valor in empleado.items():
    print(f"{clave} : {valor}")
 """

## EJERCICIO 8
""" inventario2 = {
    "lapices" : 10,
    "cuadernos": 5,
    "borradores": 8
}

print(inventario2.get("libros")) """

""" if inventario2.get("libros") == None:
    inventario2["libros"] = 15
    for clave, valor in inventario2.items():
        print(clave, valor)
else:
    print ("Libros ya esta agregado")
    for clave, valor in inventario2.items():
        print(clave, valor) """

""" if "libros" not in inventario2:
    inventario2["libros"] = 15

print(inventario2)
 """
## EJERCICIO 9

""" votos = {
    "Alice" : 5,
    "Bob": 3,
    "Charlie":4
}
total= 0
for value in votos.values():
    total=total + value
print("El total de votos es:",total)

total_votos = sum(votos.values())
print("El total de votos es:", total_votos) """

##EJERCICIO 10
""" dic1 = {"a":1, "b":2}
dic2 = {"b":3, "c":4}

dic2.update(dic1)
print(dic2) """


## NIVEL 1 
datos = {
    "nombre" : "Miguel",
    "edad" : 28
}
datos["edad"]= 27
datos["salario"] = 1000000
print(datos)
