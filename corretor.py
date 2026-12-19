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
