"""
Crea un programa que pida al usuario un número entero positivo mayor que 1 y realice lo siguiente:
Verifique si el número ingresado es primo o no.
Si no es primo, encuentre y muestre todos sus factores (divisores exactos distintos de 1 y del mismo número).
Indique la suma total de factores encontrados.
Si es primo: Muestra mensaje: "Es un numero primo".Aplicar comentarios, funciones, try/except

La tarea se envia por este medio con un enlace al documento de capturas del codigo fuente o un link de su github
"""
try:#Comprobación de codigo
    suma = 0 #Inicializar valor como 0
    # Solicitar número al usuario
    numero = int(input("Ingrese un número entero positivo mayor que 1: ")) #Petición de número
    while numero <= 1: # Validar que el número sea mayor que 1
        numero = int(input("Ingrese un número entero positivo mayor que 1: ")) #Petición de valor
    else:#De lo contrario
        for i in range(1,numero+1): #El número estará en el rango entre 1 y el mismo
            if numero % i == 0: #En el caso que la división tenga residuo cero
                print(i) #Impresión del factor
                suma +=i #Sumar todos los factores
        if (suma-1) == numero: #En el caso que el valor sea igual al número
            print("es un número primo") #Mostrar que es primo
        else: #De lo contrario
            print("La suma es: ".format(suma)) #Mostrar la suma del valor
except:#En caso de errores
    # Manejar el error si el usuario no ingresa un entero válido
    print("Error: Debe ingresar un número entero válido.")#Mostrar mensaje de error

        
            

        
    
    

