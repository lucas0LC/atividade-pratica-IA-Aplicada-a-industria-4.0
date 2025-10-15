from ML_treino import Perceptron
import json

def carregar_dados():
    with open("amostragem.json", "r", encoding="utf-8") as f:
        dados = json.load(f)
        lista = [list(item.values()) for item in dados]
    dados_completos = lista
    return dados_completos

def validar_modelo(perceptron, dados_validacao):
    print("\n--- Iniciando Validação ---")
    acertos = 0
    for linha in dados_validacao:
        entradas = linha[:-1]
        saida_esperada = linha[-1]
        previsao = perceptron.prever(entradas)
        
        if previsao == saida_esperada:
            acertos += 1
            
    acuracia = (acertos / len(dados_validacao)) * 100
    print(f"O modelo acertou {acertos} de {len(dados_validacao)} amostras.")
    print(f"Acurácia no conjunto de validação: {acuracia:.2f}%")

if __name__ == "__main__":
    dados = carregar_dados()
    tamanho_treino = int(len(dados) * 0.80)
    dados_treino = dados[:tamanho_treino]
    dados_validacao = dados[tamanho_treino:]

    print(f"Total de amostras: {len(dados)}")
    print(f"Amostras de treinamento: {len(dados_treino)}")
    print(f"Amostras de validação: {len(dados_validacao)}")

    p = Perceptron(num_entradas=6, taxa_aprendizado=0.1)
    p.treinar(dados_treino, epocas=500)

    print("\n--- Pesos Finais Encontrados ---")
    print(p.pesos)

    validar_modelo(p, dados_validacao)