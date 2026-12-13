cadastro_alunos = {}

quantidade = int(input("quantos alunos serão cadastrados? "))

for i in range(quantidade):
    print(f"\n--- Cadastro do aluno {i+1} de {quantidade} ---")

    usuario = input("digite seu nome de usuario: ")
    nota1 = float(input("digite a primeira nota: "))
    nota2 = float(input("digite a segunda nota: "))
    nota3 = float(input("digite a terceira nota: "))

    # processamento
    media = (nota1 + nota2 + nota3) / 3

    # decisao
    if media >= 8:
        print(f"{usuario}, você foi aprovado com média {media:.2f}.")
    elif media >= 6:
        print(f"{usuario}, você está de recuperação com média {media:.2f}.")
    else:
        print(f"{usuario}, você foi reprovado com média {media:.2f}.")

    # scrip2
    soma = nota1 + nota2 + nota3
    print(f"A soma das notas é: {soma:.2f}.")

    numeros_pares = 0
    for nota in (nota1, nota2, nota3):
        if nota % 2 == 0:
            numeros_pares += 1
    print(f"Quantidade de notas pares: {numeros_pares}")

    numeromaior = max(nota1, nota2, nota3)
    print(f"A maior nota é: {numeromaior:.2f}.")

    numeromenor = min(nota1, nota2, nota3)
    print(f"A menor nota é: {numeromenor:.2f}.")

    # scrip3
    def calcular_desc(media):
        if media >= 8:
            return 0.20
        elif media >= 6:
            return 0.10
        else:
            return 0.05

    desconto_aluno = calcular_desc(media)
    print(f"Descontos: {desconto_aluno:.2f}")

    # scrip4
    cadastro_alunos[usuario] = {
        "notas": [nota1, nota2, nota3],
        "media": media,
    }

# ordena os alunos pela média, do maior para o menor
ranking = sorted(
    cadastro_alunos.items(),
    key=lambda item: item[1]["media"],
    reverse=True
)

# exibe o ranking
print("\n--- RANKING ---")
for posicao, (nome, dados) in enumerate(ranking, start=1):
    print(f"{posicao}º lugar: {nome} - Média: {dados['media']:.2f}")
