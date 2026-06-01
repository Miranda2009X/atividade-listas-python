
frutas = ['maçã', 'banana', 'laranja', 'uva', 'melancia']
numeros = [10, 25, 3, 47, 8, 15, 30]


print("--- Item 5 ---")
print(f"Sem índice negativo: Primeiro = {frutas[0]}, Último = {frutas[4]}")
print(f"Com índice negativo: Primeiro = {frutas[-5]}, Último = {frutas[-1]}")


print("\n--- Item 6 ---")
frutas.append('morango')
frutas.insert(2, 'kiwi')
print(f"Lista frutas modificada: {frutas}")


print("\n--- Item 7 ---")
if 'banana' in frutas:
    frutas.remove('banana')
print(f"Lista frutas após remover 'banana': {frutas}")


print("\n--- Item 8 ---")
print("Números maiores que 15:")
for num in numeros:
    if num > 15:
        print(num, end=" ")
print()

print("\n--- Item 9 ---")
print(f"Ordem crescente: {sorted(numeros)}")
print(f"Ordem decrescente: {sorted(numeros, reverse=True)}")
print(f"Lista original intacta: {numeros}")