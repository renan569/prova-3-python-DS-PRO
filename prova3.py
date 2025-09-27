print("=== SISTEMA DE CADASTRO DE ALUNOS ===")

alunos = []  # lista que guardará os dicionários

# --- Cadastro de alunos ---
while True:
    nome = input("Nome do aluno: ")
    idade = int(input("Idade do aluno: "))

    matematica = float(input("Nota de Matemática: "))
    ciencias = float(input("Nota de Ciências: "))
    historia = float(input("Nota de História: "))

    # Criar dicionário com os dados do aluno
    aluno = {
        "nome": nome,
        "idade": idade,
        "notas": (matematica, ciencias, historia)  # tupla de notas
    }

    # Adicionar na lista
    alunos.append(aluno)

    # Perguntar se quer continuar
    continuar = input("Deseja cadastrar outro aluno? [S/N]: ").strip().upper()
    if continuar == "N":
        break

# --- Visualização de alunos ---
print("\n=== LISTA DE ALUNOS CADASTRADOS ===")
melhor_aluno = None
melhor_media = -1

for idx, aluno in enumerate(alunos, start=1):
    n1, n2, n3 = aluno["notas"]
    media = (n1 + n2 + n3) / 3

    print(f"{idx}. Nome: {aluno['nome']}, Idade: {aluno['idade']}")
    print(f"   Notas -> Matemática: {n1}, Ciências: {n2}, História: {n3}")
    print(f"   Média: {media:.2f}")

    # Verificar melhor aluno
    if media > melhor_media:
        melhor_media = media
        melhor_aluno = aluno["nome"]

# --- Melhor aluno ---
print("\n=== MELHOR ALUNO ===")
print(f"O aluno com a melhor média foi: {melhor_aluno} (Média {melhor_media:.2f})")
