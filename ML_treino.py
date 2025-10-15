import random

class Perceptron:
    def __init__(self, num_entradas, taxa_aprendizado=0.1):
        self.pesos = ([random.uniform(-0.5, 0.5) for _ in range(num_entradas)] + [1])
        print(f"Pesos iniciais: {self.pesos}")
        self.taxa_aprendizado = taxa_aprendizado

    def prever(self, entradas):
        entradas_com_bias = entradas + [1]
        u = sum(p * e for p, e in zip(self.pesos, entradas_com_bias))
        
        return 1 if u >= 0 else -1 ## 

    def treinar(self, dados_treino, epocas):
        for epoca in range(epocas):
            erro_total = 0
            correct = 0
            for linha in dados_treino:
                entradas = linha[:-1]
                saida_esperada = linha[-1]
                # Realiza a previsão com os pesos atuais                
                previsao = self.prever(entradas)
                if previsao == saida_esperada:
                    correct += 1
                
                erro = saida_esperada - previsao

                # Se houver erro, atualiza os pesos
                if erro != 0:
                    erro_total += 1
                    entradas_com_bias = entradas + [1]
                    # Aplica a Regra Delta para ajustar cada peso
                    for i in range(len(self.pesos)):
                        self.pesos[i] += (self.taxa_aprendizado * erro * entradas_com_bias[i])
            
            accuracy = (correct / len(dados_treino)) * 100
            print(f"> Epoca {epoca+1}, Erros={erro_total}, acurácia = {accuracy:.2f}%")
            if erro_total == 0:
                print("\nConvergência alcançada! O treinamento foi concluído.")
                return
