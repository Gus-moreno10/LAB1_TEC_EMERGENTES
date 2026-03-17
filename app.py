#print("Hola mundo desde Python")
#variables en python
#enteros
#edad=20
#float
#precio=50.5
#string
#nombre="Sergio Gustavo Moreno Salazar"
#bool
#bandera=True
#print("Nombre: ",nombre)
#print("edad: ",edad)
#print("precio "+str(precio))
#ENTRADA
#nombre=input("introduce tu nombre: ")
#print("Hola "+nombre)

#num1 = input("ingresa el primer numero: ")
#num2 = input("ingresa el segundo numero: ")
#conversion de str a int, stt a float
#suma = int(num1) + int(num2)
#print("la suma es: ",suma)

#num1 = input("ingresa el primer numero: ")
#num2 = input("ingresa el segundo numero: ")
#conversion de str a int, stt a float
#suma = float(num1) + float(num2)
#print("la suma es: ",suma)

#METODOS
curso= "Python para iniciantes"
print(curso.upper())
print(curso)
print(curso.lower())
print(curso.capitalize())
#BUSQUEDAS
print(curso.find("y"))
print(curso.find("cia"))
#REEMPLAZAR
print(curso.replace("para","FOR"))
print(curso)
#OPERADOR
print("FOR" in curso)
print("para" in curso)
#OPERADORES MATEMATICOS
print(10+5)
print(10-5)
print(10*5)
print(10/5)
#DIVISION ENTERA
print(10//4)
#MODULO - RESIDUO
print(10%3)
#EXPONENTE
print(2**4)
x=10
x=x+5
print(x)
#OPERADOR DE ASIGNACION COMPACTO
y=20
y+=5
print(y)
#PRECEDENCIA
x=10+(3*2)
print(x)

#EXPRESIONES BOOLEANAS TRUE O FALSE
x=3>2
print(x)

x=5 == 3
print(x)

x=5 !=3
print(x)
#AND, OR, NOT OP. LOGICOS
precio = 25
print(precio > 20 and precio < 30)
precio = 5
print(precio > 20 or precio < 30)
print(not precio > 10)

#SENTENCIAS
temperatura = input("indica la temperatura actual: ")
if temperatura > 28:
    print("esta haciendo calor")
else:
    print("hace frio")
    
if temperatura > 28:
    print("esta haciendo calor")
elif temperatura > 20:
    print("es un dia agradable")
elif temperatura > 10:
    print("hace un poco de frio")
else:
    print("hace frio, brrrr")
print("proceso concluido")
#BUCLES
contador = 12
while (contador <= 20):
    print(contador)
    contador += 1
i=1
while (i <= 10):
    print(i * "*")
    i+=1
#LISTAS
frutas = ["manzana","fresa","naranjas","pera","maracuya"]
print(frutas)
print(frutas[0])
print(frutas[4])
print(frutas[-2])
print(frutas[1:3])
#METODOS DE LISTAS
numeros = [1,2,3,4,5]
#adicionar elementos a la lista
numeros.append(6)
print(numeros)
#insertar elementos en una posicion determinada
numeros.insert(0,-1)
print(numeros)

numeros.insert(1,0)
print(numeros)
#eliminar un elemento en su primera aparicion
numeros.remove(3)
print(numeros)
#elimina contenido de la lista
numeros.clear()
print(numeros)
#verificar si un elemento se encuentra en la lista
print (8 in numeros)
#tamaño de la lista
print(len(numeros))
print(numeros)
#OBJETO RANGE
numeros = range(5)
print(numeros)

for item in numeros:
    print(item)

for item in range (5,10):
    print(item)
    
for item in range (10,20,2):
    print(item)

#TUPLAS (INMUTABLES)
numeros = (1,2,3,4,5,6)
#IMPRIMIENDO UN ELEMENTO
print(numeros[3])
#OCURRENCIA
print(numeros.count(5))
print(numeros.index(2))
#DICCIONARIOS -> ALMACEN A PARES DE CLAVE-VALOR
mi_diccionario = {'nombre':'Sergio Gustavo Moreno Salazar','edad':21,'ciudad':'La Paz'}
print(mi_diccionario)
#ACCEDER A UN VALOR
print(mi_diccionario['nombre'])
print(mi_diccionario.get('ciudad'))
#AGREGAR ELEMENTOS
mi_diccionario['profesion'] = 'Ingeniero'
print(mi_diccionario)
#eliminar un elemento
del mi_diccionario['ciudad']
print(mi_diccionario)
#obtener claves del diccionario
print(mi_diccionario.keys())
#obtener valores del diccionario
print(mi_diccionario.values())
#verificar si una clave existe
if 'ciudad' in mi_diccionario:
    print("clave encontrada")
#recorrido de un diccionario
for clave, valor in mi_diccionario.items():
    print("clave: ",clave,"valor: ",valor)

#FUNCIONES-SON BLOQUES DE CODIGO QUE REALIZA UNA TAREA ESPECIFICA Y QUE SON REUTILIZABLES
def saludar():
    print("Hola, bienvenido a cursos de Python")
#funcion con parametros
def saludo(nombre):
    print("hola "+nombre+"bienvenidos a clases")
#funcion que devuelve valores
def suma (a,b):
    return a+b
#establecer valores por defecto para los parametros de una funcion
def bienvenida(nombre="estudiante"):
    print("bienvenido ", nombre)
#funcion con argumentos variables
def sumador(*args):
    return sum(args)
#llamada a la funcion
saludar("Sergio Gustavo Moreno Salazar")
saludar("Ricardio Tapia")
resultado = suma(10,4)
print("la suma es: ",resultado)
bienvenida()
bienvenida("Susana")
print(sumador(1,2,3,4,5))
print(sumador(4,5,6))