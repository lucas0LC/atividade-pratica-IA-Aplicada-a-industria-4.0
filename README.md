# Perceptron para Controle de Forno Industrial

## 📖 Visão Geral

Este projeto é uma solução para a Atividade Prática da disciplina "Inteligência Artificial". O objetivo é desenvolver, treinar e implementar um neurônio artificial do tipo **Perceptron** para prever a necessidade de parada para manutenção de fornos em uma indústria de cimento.

A solução foi implementada em Python puro, sem o uso de bibliotecas de Machine Learning, para demonstrar o entendimento fundamental do algoritmo de treinamento (Regra Delta).

## 📂 Estrutura do Projeto

O repositório está organizado da seguinte forma:

```
.
├── 📁 util/
│   └── estruturar_amostragem.py   # Script para converter dados brutos para JSON.
├── 📜 amostragem.json         # Arquivo com os dados de amostra para treino e teste.
├── 📜 ML_treino.py           # Classe que define a arquitetura e a lógica do Perceptron.
├── 📜 main.py                 # Script principal para treinar o modelo.
├── 📜 implementacao_iot.py    # Script que simula o modelo treinado em um dispositivo IoT.
└── 📜 README.md              

```

## 🚀 Começando

### Pré-requisitos

-   Python 3.x
    

Nenhuma biblioteca externa é necessária, o projeto utiliza apenas as funcionalidades padrão do Python.

### 1. Preparação dos Dados
#### ⚠️ Os dados brutos que está no script `estruturar_amostragem.py` foi extraído do 'Gerador de Amostras.xls' fornecida pelo professor, com a inserção do RU do aluno para garantir um conjunto de dados único.

O modelo é treinado utilizando um arquivo `amostragem.json`. Um exemplo já está incluído no repositório.

Se você possui seus próprios dados brutos, pode usar o script na pasta `util` para formatá-los corretamente.

O script `estruturar_amostragem.py` irá ler os dados brutos, extrair e estruturar centenas de amostras (6 sensores + 1 saída) e salvá-las no formato JSON.


### 2. Como Treinar o Modelo

O treinamento é realizado pelo script `main.py`. Ele carrega os dados do arquivo `amostragem.json`, instancia a classe `Perceptron` e inicia o processo de ajuste dos pesos.

Ao final do treinamento, os **pesos finais** otimizados serão impressos no console.

**Para iniciar o treinamento, execute:**

```
python main.py

```

Você verá a progressão das épocas de treinamento e, no final, a lista com os pesos encontrados. **Copie esta lista de pesos**, pois você precisará dela para a próxima etapa.

### 3. Como Executar os Testes (Simulação IoT)

O script `implementacao_iot.py` simula como o modelo treinado operaria no dispositivo final. Ele não treina, apenas usa os pesos para fazer previsões.

**Antes de executar, você precisa:**

1.  Abrir o arquivo `implementacao_iot.py`.
    
2.  Colar a lista de pesos que você copiou da etapa de treinamento na variável `PESOS_FINAIS`.
    

**Para executar a simulação, rode o comando:**

```
python implementacao_iot.py

```

O script irá processar algumas amostras de teste pré-definidas e imprimir a decisão do neurônio (`-1` para continuar, `1` para parar), demonstrando que o modelo está funcional.

## 🏛️ Arquitetura do Modelo

A arquitetura utilizada é a de um Perceptron de camada única, com 6 entradas para os sensores, 1 entrada de bias e uma única saída binária.
![alt text](util/image.png)


## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.
