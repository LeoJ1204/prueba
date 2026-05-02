#Ejemplo de Python para Formacion complemetaria
x = 5
y = 10

print ("El valor de 5 * 10 es: ", x * y)
print ("Realizado")

nombre = input("Coloca tu primer nombre: ")
apellido = input("Coloca tu apellido: ")

print ("El nombre completo es: " +  nombre + " " + apellido)

edad = int(input("Ingrese su edad "))

total = edad + 150
print (total)

if ( edad > 18 ):
    print ("Puede entrar al cine adulto")
else:
    print ("---- !!! OJO !!! ----")
    
    """ Otra cosa """
    
    """ Funciones simples con parametros y retorno."""
    
    def saludar(nombre):
        """ Retorna un saludo simple."""
        return f"Hola, {nombre}"
    
    
    def sumar(num1,num2):
    
    if __name__ == "__main__":