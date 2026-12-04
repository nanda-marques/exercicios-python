matriz = [
    [2, 3],
    [1, 4]
]

all(len(linha) == len(matriz) for linha in matriz)

from numpy import linalg 

sorted(matriz, reverse=True)