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





if __name__ == "__main__":
    args = sys.argv[1:]
    dicionario_in = open(args[0], encoding="utf-8")
    entrada_in = open(args[1], encoding="utf-8")
    file_out_name = args[2]
    valid_words = carregarDicionario(args[0])
    texto = entrada_in.read()
    #palavras = extrairPalavras(texto)