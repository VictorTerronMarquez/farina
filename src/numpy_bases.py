
## Este documento será una introducción a NumPy que 
## es una librería de python con la que vamos a trabajar

# Instalamos numpy escribiendo en el cmd del sistema:
# pip install numpy

import numpy as np     # Convención llamar así a numpy

# Sin numpy
lista_1 = [5, 7, 9]
lista_2 = [4, 5, 6]
for i in range(len(lista_1)):       # Para operar dos listas habría que escribir un bucle
    lista_1[i] = lista_1[i] - lista_2[i]
print("Sin numpy:", lista_1)

# Con numpy 
lista_1 = np.array([5, 7, 9])
lista_2 = np.array([4, 5, 6])           # Con numpy trabajamos con vectores y matrices 
print("Con numpy:", lista_1 - lista_2)  # facilitandonos el trabajo


matriz_3x3 = np.array([[1,2,3],[4,5,6],[7,8,9]])
print("\nArrays de más de 1 dimension (matrices):\n", np.array([[1,2], [3,4]]))
print("\nUna matriz 3*3:\n", matriz_3x3) 

print("\nArray de n ceros", np.zeros(3))
print("\nArray de n unos", np.ones(3))
print("\nArray con un rango de 0 a n-1, en este caso n=3", np.arange(3))
print("\nArray de una sucesion aritmética:", np.arange(1, 16, 3)) # arrange(val inicial, n, r) 
                                                                  # llegando a n - 1

print("\nArray que fracciona en n - 1 trozos un intervalo: ", np.linspace(0, 1, 5))
print("\n\nMatriz indentidad orden n: ", np.eye(3))


##############################
print("\n\nMatrices o Arrays con valores random entre 0 y 1", np.random.rand(4))
print("\n", np.random.rand(2,5))
##############################


print("\nEl producto de dos vectores es otro vector de mismo orden cuyos valores son los productos a pares:", lista_1*lista_2)
print("Lo mismo con la división: ", lista_1/lista_2)

print("Tambien se le puede sumar o multiplicar escalares:\n", lista_1, "+ 5 =", lista_1+5)
print("",lista_1, "* 3 =", lista_1 * 3)

print("INDEXACION Y SLICING, igual que en python")

print("Tamaño: ", matriz_3x3.shape)
print("Número de valores: ", matriz_3x3.size)
print("Tipo de dato dentro del array: ", matriz_3x3.dtype)
print("Otro tipo de dato: ", np.array([True, False]).dtype)

a = np.arange(6)
print("Para cambiar el formato de un array: ", a.reshape(2, 3))
