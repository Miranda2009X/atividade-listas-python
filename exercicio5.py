
turma = [
    ['Alice', 8.0, 7.5, 9.0],
    ['Bruno', 6.5, 7.0, 8.0],
    ['Carla', 9.5, 9.0, 9.5],
    ['Diego', 5.0, 6.0, 5.5],
    ['Elena', 7.0, 8.5, 7.5]
]


print("--- 1. Nome e Média de cada aluno ---")
medias_individuais = []
for aluno in turma:
    nome = aluno[0]
    # aluno[1:] pega as 3 notas da sublista
    media_aluno = sum(aluno[1:]) / len(aluno[1:])
    medias_individuais.append(media_aluno)
    print(f"Aluno: {nome:<7} | Média: {media_aluno:.2f}")


print("\n--- 2. Aluno com maior média ---")
maior_media = -1
nome_maior_media = ""

for aluno in turma:
    media_aluno = sum(aluno[1:]) / len(aluno[1:])
    if media_aluno > maior_media:
        maior_media = media_aluno
        nome_maior_media = aluno[0]
print(f"Maior média foi de {nome_maior_media} ({maior_media:.2f})")


print("\n--- 3. Situação dos Alunos ---")
aprovados = []
reprovados = []

for aluno in turma:
    media_aluno = sum(aluno[1:]) / len(aluno[1:])
    if media_aluno >= 6.0:
        aprovados.append(aluno[0])
    else:
        reprovados.append(aluno[0])
print(f"Aprovados: {', '.join(aprovados)}")
print(f"Reprovados: {', '.join(reprovados)}")


media_geral = sum(medias_individuais) / len(medias_individuais)
print(f"\n4. Média geral da turma: {media_geral:.2f}")

print("\n--- 5. Ranking Atualizado (Ordem Decrescente) ---")
turma.append(['Felipe', 8.0, 7.5, 8.5])


turma_ordenada = sorted(turma, key=lambda x: sum(x[1:]) / len(x[1:]), reverse=True)

for posicao, aluno in enumerate(turma_ordenada, start=1):
    m_aluno = sum(aluno[1:]) / len(aluno[1:])
    print(f"{posicao}º Lugar: {aluno[0]:<7} - Média: {m_aluno:.2f}")