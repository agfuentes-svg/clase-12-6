lista_productos = []

def valida_codigo(cod):
    try:
        c = int(cod)
        if c > 0:
            return True
        return False
    except:
        return False
    
def valida_nombre(nom):
    if len(nom.strip()) >= 3:
        return True
    return False

def valida_precio(precio):
    try:
        p = int(precio)
        if p >= 100 and p<=50000:
            return True
        return False
    except:
        return False
    
def ingresar_producto(lista):
    codigo = input("Ingrese codigo del producto: ")
    resp = valida_codigo(codigo)
    if resp == False:
        print("Ingrese código numerico mayor a 0.")
        return False
    nombre = input("Ingrese nombre del producto: ")
    resp = valida_nombre(nombre)
    if resp == False:
        print("Nombre sin espacios y minimo sin caracteres.")
        return False
    precio = input("Ingrese precio del producto: ")    
    resp = valida_precio(precio)
    if resp == False:
        print("precio debe ser un numero entre 100 y 50000")
        return False
    
    producto = {
        "codigo": int(codigo),
        "nombre": nombre, 
        "precio": int(precio)
    }
    lista.append(producto)
    return True


def menu():
    print("== Menu almacén ==")
    print("1. Ingresar")
    print("2. Listar")
    print("3. Salir")
    
def seleccione():
    try:
        op = int(input("Seleccione: "))
        return op
    except:
        print("Opcion incorrecta, seleccione un número.")
        return 0
    
def rutas(op):
    match op:
        case 1:
            print("== Ingresar ==")
            resp = ingresar_producto(lista_productos)
            if resp == True:
                print("Producto agregado")
            else: 
                print("No agrego prodcuto")
        case 2:
            print("== Listar ==")
        case 3:
            print("== Salir ==")

ciclo = True
while ciclo:
    menu()
    opcion = seleccione()
    rutas(opcion)
    if opcion == 3:
        ciclo = False