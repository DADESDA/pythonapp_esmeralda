#variables
nombre = "juan" #string
edad = 20 # int
altura = 7.75 # float
es_requerido = True # bool

print (nombre)
print(edad)
print(altura)
print (es_requerido)

print(type(nombre))

#operadores
numA = 10
numB = 3

print(numA + numB)
print(numA - numB)
print(numA * numB)
print(numA / numB)
print(numA % numB)

print(numA < numB)
print(numA > numB)
print(numA == numB)
print(numA != numB)

nombre_usuario =input("ingrese su nombre")
print ("hola", nombre_usuario)
edad_usuario = int (input("ingrese su edad"))
print ("edad ", edad_usuario)
# condicionales
if edad_usuario >= 18:
    print ("eres mayor")
else:
    print("eres menor")

#listas
frutas =["manzana", "pera", "uva"]
print (frutas [2])
frutas.append("naranja")
frutas.remove("pera")

for f in frutas:
    print (f)

def sumar (num1,num2):
    return num1 + num2

resultado = sumar (5,6)
print ("funcion sumar", resultado)
    
    