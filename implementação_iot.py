"""
Este script representa o software final que seria embarcado no microcontrolador
do acionador IoT na indústria de cimento. Sua única função é receber as leituras
dos sensores e, utilizando os pesos pré-treinados, decidir se o forno deve
parar (1) ou continuar a produção (-1).
"""
# PESOS FINAIS: Estes são os valores encontrados e validados na Parte 1,
# selecionados pela sua alta performance de generalização.
# A lista contém os pesos w1 a w6, seguidos pelo peso de bias (w_bias).
PESOS_FINAIS = [
    21.14268103449006, 
    6.992391497838664, 
    21.55863472495991, 
    47.13075708330688, 
    19.135798236993228, 
    1.559314271304187, 
    -590.3999999999972]

def prever_parada(sensores):
    """
    Função principal que seria executada no microcontrolador.
    Recebe uma lista com 6 leituras de sensores e retorna a decisão do neurônio.
    - Argumentos: sensores (list): Uma lista com 6 valores numéricos.
    - Retorna (int): -1 para manter a produção ou 1 para iniciar parada.
    """
    if len(sensores) != 6:
        return "Erro: A lista de sensores deve conter 6 valores."
    entradas_com_bias = sensores + [1]
    
    # Calcula o potencial de ativação (u) como a soma ponderada das entradas.
    u = 0.0
    for i in range(len(PESOS_FINAIS)):
        u += PESOS_FINAIS[i] * entradas_com_bias[i]
        
    # Aplica a função de ativação.
    decisao = 1 if u >= 0 else -1
    print(decisao)
    return decisao

# --- EVIDÊNCIA DE FUNCIONAMENTO ---
# Esta seção simula a operação do dispositivo IoT, servindo como
# demonstração de que o código é funcional.
if __name__ == "__main__":
    print("--- Simulação do Acionador IoT ---")

    dados = [
        ([2, 7, 9, 5, -2, -2], -1),
        ([9, 7, 6, 5, -1, 4], 1),
        ([5, 5, -1, 8, 3, 7], -1),
        ([-2, 9, 1, 2, 8, 0], -1),
        ([5, 4, 4, 9, 6, 3], 1),
        ([8, 6, 7, 9, 8, 7], 1),
        ([2, 6, 2, 8, 4, 6], -1),
        ([7, 8, 0, 7, 8, 8], 1),
        ([8, 0, -2, -2, 6, 1], -1),
        ([8, 2, 1, 4, 5, -2], -1),
        ([4, 1, 8, -1, 5, 8], -1),
        ([-2, -1, 1, 1, 5, 6], -1),
        ([2, 2, 8, 7, 1, 2], -1),
        ([-2, 9, 6, 7, 9, 0], 1),
        ([5, -2, 6, 4, 1, 2], -1),
        ([2, 7, -1, 9, 7, 9], 1),
        ([6, 9, 9, 2, 1, 7], -1),
        ([2, 8, 3, 9, -2, 7], -1),
        ([8, 3, 5, 9, 2, 9], 1),
        ([6, -2, 8, 6, 9, 0], 1),
        ([-1, -1, -2, -2, 2, 7], -1)
    ]
    for i, (amostra, esperado) in enumerate(dados, start=1):
        print(f"Amostra {i}: {amostra} -> Esperado: {esperado} | Previsto:", end=" ")
        prever_parada(amostra)