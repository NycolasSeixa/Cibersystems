import numpy as np

# 1. _________________________________________________ #
'''
lista = [1,2,3]

array = [[1,2,3],[4,5,6]]
array[0][2] = 'a'
print(array[0][2])
'''

# 2. _________________________________________________ #
'''
array = np.array([
    [1,2,3,4],
    [1,2,3,4],
    [1,2,3,4]
    ])

print(array.shape)
print(array.ndim)
'''

# 3. _________________________________________________ #
'''
array = np.arange(0,51,5)
print(array)
'''

# 4. _________________________________________________ #
'''
array = np.arange(1,21)
# array = np.reshape(array, (4,5))
array = np.reshape(array, (2,2,5))
print(array)
'''

# 5. _________________________________________________ #
'''
print(np.zeros((2,5)), '\n')
print(np.ones((2,5)), '\n')
print(np.full((2,5),255))
print(np.full((10,10),True))
'''

# 6. _________________________________________________ #
'''
print(np.linspace(1,10,10))
print(np.linspace(1,10,19))
'''

# 7. _________________________________________________ #
'''
print(np.random.rand())
print(np.random.randint(0,10,10))
print(np.random.randint(0,10,10).reshape(2,5))
print(np.random.randint(0,10,(2,5)))
'''

# 8. _________________________________________________ #
'''
array = np.random.randint(0,50,10)
print(f'Valor Max do Array: {array.max()}')
print(f'Valor Min do Array: {array.min()}')

print(f'Index do maior Valor: {array.argmax()}')
print(f'Index do menor Valor: {array.argmin()}')

print(f'Média dos Valores: {array.mean()}')
print(f'Desvio Padrão: {array.std()}')
print(f'Variância dos Valores: {array.var()}')
print(f'Mediana dos Valores: {np.median(array)}')
print('-'*30)
'''

# 9. _________________________________________________ #
'''
array = np.random.randint(0,50,10)
print(array)
print(array[:5]) # Do começo até o quinto
print(array[5:10:2]) # Do quinto ao ultimo de 2 em 2
'''

# 10. _________________________________________________ #
'''
'''
lista = [[1,2,3],
         [4,5,6]]

print(lista[1][2]) # >> 6

array = np.array([[1,2,3],[4,5,6]])
print(array[1,2]) # >> 6

# 11. _________________________________________________ #
'''
array = np.array([1,2,3,4,5,6,7,8,9])

print(array[array>3])
'''

# 12. _________________________________________________ #
'''
array = np.random.randint(0, 10, 9)
print(array,'\n')

array = array.reshape(3, 3)
print(array, '\n')

array[array % 2 != 0] = 0

# for i in range(3):
#     for j in range(3):
#         if array[i][j] % 2 != 0:
#             array[i][j] = 0

print(array)        
'''

# 13. _________________________________________________ #
'''
a = np.random.randint(0,50,5)
b = np.random.randint(0,50,5)

print(f'A: {a}')
print(f'A + 10: {a+10}')
print(f'Soma: {np.sum(a)}\n')

print(f'A: {a}')
print(f'B: {b}')

print(f'Soma: {a + b}') # np.add(a,b)
print(f'Subtracao: {a - b}') # np.subtract(a,b)
print(f'Multiplicacao: {a * b}') # np.multiply(a,b)
print(f'@: {a @ b}')
'''

# 14. _________________________________________________ #
'''
array = np.random.randint(0, 10, (2,3))
print(array,'\n')

array = np.reshape(array, (3,2))
print(array,'\n')

array[0] += 5
print(array,'\n')

array[1] *= 3
print(array,'\n')

array[0][1] /= 2
array[1][1] /= 2
array[2][1] /= 2
print(array,'\n')
'''