""" nums = [3,7,2,9]
if max(nums)>8:
    print("El numero mayor de la lista,",int(max(nums)),",es mayor que el numero 8")
else:
    print("El numero mayor de la lista no es mayor que el numero 8")
 """


""" cntdNums = 0
while int(cntdNums) <= 1:
    cntdNums = input("Ingresa la cantidad de numeros a colocar a la lista: ")
    if int(cntdNums) <= 1:
        print("Error, la cantidad de numeros debe ser mayor a 1")

nums = []
for i in range(int(cntdNums)):
    num=input("Ingresa un numero: ")
    nums.append(int(num))

if nums[1] < 12 :
    print("El segundo numero es menor que 12")
else:
    print("El segundo numero no es menor que 12")
if nums[-1] > 15:
    print("y el ultimo numero es mayor que 15")
else:  
    print("y el ultimo numero no es mayor que 15")
 """
""" numEds = 0

while int(numEds) <= 1:
    numEds = input("Ingresa la cantidad de numeros a colocar a la lista: ")
    if int(numEds) <= 1:
        print("Error, la cantidad de numeros debe ser mayor a 1")

edades =[]
for i in range(int(numEds)):
    edad=input("Ingresa una edad: ")
    edades.append(int(edad))

if edades[0] and edades[-1] > 15:
    print("El primer y ultimo numero son mayores que 15")
else:
    print("El primer y ultimo numero no son mayores que 15") """


""" cuidades = ("Bogota","Lima","Santiago","Montevideo","Caracas")
print(cuidades[0], cuidades[-1], len(cuidades)) """

""" coord= (4,5,6)
print(coord[0]+coord[-1]+ len(coord)) """

""" frutas1 = ["manzana","banana","cereza","kiwi"]
frutas2 = ["naranja","kiwi","melon"]
frutas3 = frutas1 + frutas2
print(len(frutas3))
print(len(set(frutas3))) """

""" empleados = ["Juan","Ana","Pedro","Luisa","Marta"]
if "Ana" in empleados:
    print("Ana es una empleada")
else:
    print("Ana no es una empleada")
 """

""" datosPersona= ("Nicolas", 28, "Bolivia","profesor")
print("Buenas tardes, mi nombre es", datosPersona[0])

tupla1 = (5,6,8)
tupla2 = (7,2,6)

x,y,z = tupla1
a,b,c = tupla2
sum1 = x + y + z 
sum2 = a + b + c

if sum1 > sum2:
    print("La primera tupla tiene una suma mayor")
elif sum2 > sum1:
    print("La segunda tupla tiene una suma mayor")  
else:
    print("Ambas tuplas tienen la misma suma")  
 """

""" inicio = (11,6,2023)
fin = (25,12,2025)
fecha = (12,11,2025)
 if fecha >= inicio and fecha <= fin:
    print("La fecha está dentro del rango")
else:
    print("La fecha está fuera del rango") 

in inicio > fecha or fin < fecha:
    print("La fecha está fuera del rango") """

 
productos = ({"laptop":1500}, {"telefono":1800}, {"tablet":600})
print(max(productos))
