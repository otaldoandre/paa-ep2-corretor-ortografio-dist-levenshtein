def distanciaLevenshtein(a: str, b: str) -> int:
    """
    Calcula a distância de Levenshtein entre as sequências de caracteres 'a' e 'b'
    utilizando Programação Dinâmica com preenchimento iterativo de tabela bidimensional.
    """
    m = len(a)
    n = len(b)

    # Tabela bidimensional D com (m + 1) linhas e (n + 1) colunas.
    # D[i][j] representa a distância entre os prefixos a[:i] e b[:j].
    D = [[0] * (n + 1) for _ in range(m + 1)]

    # Casos básicos:
    # Transformar um prefixo de 'a' de comprimento i em sequência vazia exige i remoções.
    for i in range(m + 1):
        D[i][0] = i

    # Transformar a sequência vazia em um prefixo de 'b' de comprimento j exige j inserções.
    for j in range(n + 1):
        D[0][j] = j

    # Preenchimento iterativo da tabela (linha por linha, da esquerda para a direita).
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            # Em Python, o i-ésimo caractere de 'a' está em a[i - 1]
            # e o j-ésimo caractere de 'b' está em b[j - 1].
            custo = 0 if a[i - 1] == b[j - 1] else 1

            remocao = D[i - 1][j] + 1
            insercao = D[i][j - 1] + 1
            substituicao = D[i - 1][j - 1] + custo

            D[i][j] = min(remocao, insercao, substituicao)

    # A célula D[m][n] contém a distância entre as sequências completas.
    return D[m][n]