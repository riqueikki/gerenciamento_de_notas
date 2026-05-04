# =============================================================================
# GERENCIADOR DE NOTAS ESCOLARES
# Autor: Seu Nome
# Descrição: Script para calcular média e situação final de alunos.
# =============================================================================


def coletar_nome_aluno():
    """
    Solicita e retorna o nome do aluno.
    Bloco 1 — Entrada de dados simples (string).
    Nomes não precisam de validação numérica, então apenas lemos e
    removemos espaços extras com .strip().
    """
    nome = input("Digite o nome do aluno: ").strip()

    # Garante que o campo não fique vazio
    while not nome:
        print("⚠️  O nome não pode estar vazio. Tente novamente.")
        nome = input("Digite o nome do aluno: ").strip()

    return nome


def coletar_nota(bimestre):
    """
    Solicita uma nota para o bimestre indicado e a retorna como float.
    Bloco 2 — Tratamento de erros de entrada.

    Usamos um loop 'while True' para continuar pedindo até receber
    um valor válido. O 'try/except' captura o erro quando o usuário
    digita algo que não é número (ex: letras, símbolos).
    """
    while True:
        try:
            nota = float(input(f"  Nota do {bimestre}º bimestre (0 a 10): "))

            # Valida se a nota está dentro do intervalo permitido
            if not (0 <= nota <= 10):
                print("  ⚠️  A nota deve estar entre 0 e 10. Tente novamente.")
                continue  # Volta ao início do loop

            return nota  # Nota válida: encerra o loop e retorna o valor

        except ValueError:
            # Erro disparado quando float() recebe algo que não é número
            print("  ❌ Entrada inválida! Digite apenas números (ex: 7.5).")


def calcular_media(notas):
    """
    Recebe uma lista de notas e retorna a média aritmética simples.
    Bloco 3 — Cálculo.

    Média aritmética: soma de todos os valores dividida pela quantidade.
    Usamos sum() e len() para tornar o código mais legível e pythônico.
    """
    media = sum(notas) / len(notas)
    return media


def verificar_situacao(media):
    """
    Recebe a média e retorna a situação do aluno como string.
    Bloco 4 — Lógica de decisão (if / elif / else).

    Regras:
      >= 7.0  → Aprovado
      >= 5.0  → Recuperação
      < 5.0   → Reprovado
    """
    if media >= 7.0:
        return "✅ Aprovado"
    elif media >= 5.0:
        return "⚠️  Recuperação"
    else:
        return "❌ Reprovado"


def exibir_relatorio(nome, notas, media, situacao):
    """
    Recebe todos os dados e imprime o relatório formatado no terminal.
    Bloco 5 — Saída de dados / formatação.

    Usamos f-strings para interpolar variáveis dentro das strings e
    :.2f para formatar floats com exatamente 2 casas decimais.
    """
    largura = 45  # Define a largura do relatório para alinhamento

    print("\n" + "=" * largura)
    print("       RELATÓRIO DE DESEMPENHO ESCOLAR")
    print("=" * largura)
    print(f"  Aluno   : {nome}")
    print("-" * largura)

    # Itera sobre a lista de notas com enumerate para obter o índice (bimestre)
    for i, nota in enumerate(notas, start=1):
        print(f"  {i}º Bimestre: {nota:.2f}")

    print("-" * largura)
    print(f"  Média Final : {media:.2f}")
    print(f"  Situação    : {situacao}")
    print("=" * largura + "\n")


def main():
    """
    Função principal — orquestra todo o fluxo do programa.
    Bloco 6 — Ponto de entrada.

    Boas práticas ditam que a lógica principal fique dentro de uma
    função main() e não solta no escopo global. O bloco
    'if __name__ == "__main__"' garante que main() só rode quando
    o arquivo for executado diretamente (e não ao ser importado).
    """
    print("\n" + "=" * 45)
    print("    SISTEMA DE GERENCIAMENTO DE NOTAS")
    print("=" * 45 + "\n")

    # --- Coleta de dados ---
    nome_aluno = coletar_nome_aluno()

    print(f"\nDigite as 4 notas bimestrais de {nome_aluno}:")
    notas_aluno = []

    for bimestre in range(1, 5):          # Itera de 1 a 4
        nota = coletar_nota(bimestre)
        notas_aluno.append(nota)          # Adiciona a nota válida à lista

    # --- Processamento ---
    media_final = calcular_media(notas_aluno)
    situacao_final = verificar_situacao(media_final)

    # --- Saída ---
    exibir_relatorio(nome_aluno, notas_aluno, media_final, situacao_final)


# Ponto de entrada do script
if __name__ == "__main__":
    main()