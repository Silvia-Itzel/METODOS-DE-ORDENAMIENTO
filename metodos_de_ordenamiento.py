# ===============================
#  Métodos de Ordenamiento en Python
#  Burbuja - Inserción - Selección
# ===============================

# ---------- MÉTODO BURBUJA ----------
def burbuja(lista):
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista

# ---------- MÉTODO INSERCIÓN ----------
def insercion(lista):
    for i in range(1, len(lista)):
        key = lista[i]
        j = i - 1
        while j >= 0 and key < lista[j]:
            lista[j + 1] = lista[j]
            j -= 1
        lista[j + 1] = key
    return lista

# ---------- MÉTODO SELECCIÓN ----------
def seleccion(lista):
    n = len(lista)
    for i in range(n):
        minimo = i
        for j in range(i + 1, n):
            if lista[j] < lista[minimo]:
                minimo = j
        lista[i], lista[minimo] = lista[minimo], lista[i]
    return lista


# ===============================
# PRUEBAS DE LOS TRES MÉTODOS
# ===============================

numeros = [34, 12, 56, 1, 9, 3]
puntajes = [22, 5, 17, 30, 11]
edades = [19, 14, 22, 16, 18]

print("Original burbuja:", numeros)
print("Ordenado con burbuja:", burbuja(numeros.copy()))

print("\nOriginal inserción:", puntajes)
print("Ordenado por inserción:", insercion(puntajes.copy()))

print("\nOriginal selección:", edades)
print("Ordenado por selección:", seleccion(edades.copy()))
