
"""
Nombre :diego alfonso lopez rodriguez
Grupo :2I
Fecha :12/mar/26

Clase Restaurante con menu, reservaciones y manejo de ordenes
Escribe una clase llamada Restaurante con los atributos menu, agenda, y ordenes
Realizas las siguientes operaciones:
Agregar platillos al menu.
Tener la posibilidad de hacer reservaciones
Tomar las ordenes de los clientes.
Mostrar el mennu.
Mostrar el listado de reservaciones.
Mostrar las ordenes.
Utilizar diccionarios y listas para almacenar los datos.
"""
#bienvenido a pepe,s restaurnt el menu a continuacion es...
print("1 ensalda cesar")
print("2 espagueti")
print("3 pizza")
print("4 pastel de carne")
print("5 sopa de caracol")
menu=int(input("eliga su platillo: "))
if menu==1:
    print("elegiste ensalada cesar espere un momento")
elif menu==2:
    print("elegiste espaguetti espera un momento")
elif menu==3:
    print("elegiste pizza espera un momento")
elif menu==4:
    print("elegiste pastel de carne espere un momento")
elif menu==5:
    print("elegiste sopa de caracol")
else:
    print("aun en espera...")
#bienvenido a las reservaciones tiene reservacion....?
print("1 tengo reservacion")
print("2 vengo por una reservacion")
print("3 no tengo reservacion")
reservacion=int(input("tengo...: "))
if reservacion==1:
   print("si tengo reservacion")
elif reservacion==2:
    print("vengo por una reservacion")
elif reservacion==3:
    print("no tengo reservacion")
else:
    print("tiene o no....?")
#menu de bebidas...
print("1 copa de chanpan")
print("2 copa de vodka")
print("3 copa de vino")
print("4 agua mineral")
print("5 jugo de frutas")
print("6 refresco coca cola")
bebidas=int(input("elije tu bebida: "))
if bebidas==1:
    print("elegiste copa de chanpan espera")
elif bebidas==2:
    print("elegiste copa de vodka espera")
elif bebidas==3:
    print("elegiste copa de vino espera")
elif bebidas==4:
    print("agua mineral")
elif bebidas==5:
    print("jugo de frutas")
elif bebidas==6:  
    print("elegiste refresco coca cola espere")
else:
    print("aun en espera...")
"""
Resultado:
"""




