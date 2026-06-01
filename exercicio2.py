
letras = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']


print(f"1. 4 primeiros: {letras[:4]}")


print(f"2. Do 3º ao 7º elemento: {letras[2:7]}")

# 3. Extraia os 3 últimos elementos usando slicing
print(f"3. 3 últimos: {letras[-3:]}")


print(f"4. Cópia invertida: {letras[::-1]}")

# 5. Extraia apenas os elementos de índice par (0, 2, 4, ...)
print(f"5. Elementos de índice par: {letras[::2]}")