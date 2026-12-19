"""
Projeto e Análise de Algoritmos - EP2: Corretor Ortográfico Baseado em Distância de Levenshtein

Integrantes:
    - André Alves Paula da Costa - 834681
    - Rick Robert Tomaz Rezende - 831595
    - Vinicius Souza Rodrigues - 833212


Link do vídeo: x

"""
import sys


# python corretor.py br-utf8.txt entrada.txt saida.txt
def carregarDicionario(caminho):
    valid_words = set()
    with open(caminho, encoding="utf-8") as file_in:
        for line in file_in:
            palavra = line.strip().lower()
            if palavra and palavra.isalpha():
                valid_words.add(palavra)
    return valid_words

def extrairPalavras(texto):
    palavras = []
    if len(texto) == 0:
        return palavras
    texto = texto.replace("\r\n", "\n")
    coluna = 1
    primeiro_char_col = 1
    linha = 1

    palavra = ""
    for caractere in texto:
       #print(caractere)
        if caractere.isalpha():
            if not palavra:
                primeiro_char_col = coluna
            palavra += caractere
        else:
            if palavra:
                palavras.append((linha, primeiro_char_col, palavra))
                palavra = ""
        if caractere == "\n":
            linha += 1
            coluna = 1
        else:
            coluna+= 1
    if palavra:
        palavras.append((linha, primeiro_char_col, palavra))
    print(palavras)
    return palavras
    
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
    
def sugerirCorrecoes(palavra, dicionario, k=3):
    alvo = palavra.lower()
    candidatas = []

    for termo in dicionario:
        dist = distanciaLevenshtein(alvo, termo)
        candidatas.append((dist, termo))

    candidatas.sort()
    return [(termo, dist) for dist, termo in candidatas[:k]]

if __name__ == "__main__":
    args = sys.argv[1:]
    dicionario_in = open(args[0], encoding="utf-8")
    entrada_in = open(args[1], encoding="utf-8")
    file_out_name = args[2]
    valid_words = carregarDicionario(args[0])
    texto = entrada_in.read()
    palavras = extrairPalavras(texto)
