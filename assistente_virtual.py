
print("=" * 50)
print("        ASSISTENTE VIRTUAL PYTHON")
print("                 V1.3")
print("=" * 50)
print("Seja bem-vindo ao meu assistente virtual!")

# Validação do nome
while True:
    nome = input("Qual é o seu nome? ").strip().title()

    if len(nome) == 0:
        print("Por favor, digite um nome!")
        continue

    break

print(f"Prazer em conhecer você, {nome}!")

# Validação da área de interesse
while True:
    area = input("Qual área da tecnologia você deseja seguir? ").strip().title()

    if len(area) == 0:
        print("Você precisa digitar qual área da tecnologia deseja seguir!")
        continue

    break

print(f"A área de {area} é uma ótima escolha!")

# Histórico de consultas
historico = []

# Dicionário de respostas
respostas = {
    "python": "Python é excelente para inteligência artificial e automação!",
    "java": "Java é excelente para desenvolvimento de sistemas!",
    "javascript": "JavaScript é excelente para desenvolvimento web!",
    "c": "C é excelente para sistemas embarcados!",
    "c++": "C++ é excelente para jogos e sistemas de alto desempenho!",
    "c#": "C# é excelente para jogos e aplicações .NET!",
    "php": "PHP é excelente para desenvolvimento web back-end!",
    "kotlin": "Kotlin é excelente para desenvolvimento Android!"
}

# Exibição das linguagens disponíveis
print("\nLINGUAGENS DISPONÍVEIS:")

for linguagem in respostas:
    print(f"- {linguagem.title()}")

print("\nDigite 'sair' para encerrar a conversa.\n")

# Repetição das consultas
while True:
    linguagem = input("Qual linguagem de programação você deseja aprender? ")
    linguagem = linguagem.strip().lower()

    if len(linguagem) == 0:
        print("Por favor, digite uma linguagem!")
        continue

    if linguagem == "sair":
        break

    historico.append(linguagem)

    print(respostas.get(linguagem, "Essa também é uma ótima linguagem!"))

# Resumo da conversa
print("=" * 50)
print("RESUMO DA CONVERSA")
print("=" * 50)

if len(historico) == 0:
    print("Nenhuma linguagem foi consultada.")
else:
    print("Linguagens consultadas:")

    for linguagem in historico:
        print(f"- {linguagem}")

print(f"Total de consultas: {len(historico)}")
print(f"Até logo, {nome}! Obrigado por conversar comigo!")
