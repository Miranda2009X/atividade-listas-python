
palavras = ['python', 'lista', 'programação', 'código', 'loop', 'função']
numeros = list(range(1, 21)) # 1 até 20


quadrados = [x**2 for x in range(1, 11)]
print(f"1. Quadrados de 1 a 10: {quadrados}")


pares = [num for num in numeros if num % 2 == 0]
print(f"2. Números pares de 1 a 20: {pares}")


tamanhos = [len(p) for p in palavras]
print(f"3. Comprimento das palavras: {tamanhos}")


longas_maiusculas = [p.upper() for p in palavras if len(p) > 5]
print(f"4. Palavras > 5 letras (MAIÚSCULAS): {longas_maiusculas}")

tuplas_quadrados = [(x, x**2) for x in range(1, 6)]
print(f"5. Tuplas (número, quadrado): {tuplas_quadrados}")