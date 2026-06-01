
notas = [7.5, 8.0, 6.0, 9.5, 5.5, 8.5, 7.0, 9.0, 6.5, 8.0]
nomes = ['Carlos', 'Ana', 'Bruno', 'Ana', 'Diego', 'Ana', 'Bruno']


media = sum(notas) / len(notas)
print(f"1. Média das notas: {media:.2f}")


maior_nota = max(notas)
menor_nota = min(notas)
acima_da_media = sum(1 for nota in notas if nota > media)

print(f"2. Maior nota: {maior_nota}")
print(f"   Menor nota: {menor_nota}")
print(f"   Quantidade de alunos acima da média ({media:.2f}): {acima_da_media}")

total_ana = nomes.count('Ana')
print(f"3. O nome 'Ana' aparece {total_ana} vezes.")

indice_bruno = nomes.index('Bruno')
print(f"4. O índice da primeira ocorrência de 'Bruno' é: {indice_bruno}")

nomes_unicos = []
for nome in nomes:
    if nome not in nomes_unicos:
        nomes_unicos.append(nome)
print(f"5. Nomes sem repetição (mantendo a ordem): {nomes_unicos}")