# Sistema de Alerta — Risco de Evasão Escolar

Aplicação em **Streamlit** que utiliza um modelo de **Random Forest** para estimar a probabilidade de evasão (dropout) de alunos, a partir de dados acadêmicos e socioeconômicos.

## 📊 Funcionalidades

- Treinamento automático de um modelo de classificação (`RandomForestClassifier`) sobre a base de dados de alunos.
- Cálculo da probabilidade de evasão para cada aluno do conjunto de teste.
- Classificação em três níveis de risco: **Baixo**, **Médio** e **Alto**.
- Painel interativo com métricas resumidas e tabela filtrável/ordenável, com destaque visual por cor conforme o nível de risco.

## 🛠️ Tecnologias

- Python
- Pandas
- Scikit-learn
- Streamlit

## 📁 Estrutura do projeto

```
EvasãoEscolar/
├── app.py                  # Aplicação Streamlit
├── dados/
│   └── data.csv             # Base de dados de alunos
├── requirements.txt
└── README.md
```

## ▶️ Como executar

1. Clone o repositório:
   ```bash
   git clone https://github.com/MateusSilva-TI/Evas-o-Escolar2.0.git
   cd Evas-o-Escolar2.0
   ```

2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

3. Execute a aplicação:
   ```bash
   streamlit run app.py
   ```

4. Acesse no navegador o endereço indicado no terminal (geralmente `http://localhost:8501`).

## 📌 Sobre os dados

O arquivo `data.csv` contém informações acadêmicas e demográficas de alunos, incluindo a coluna `Target`, que indica se o aluno se formou (`Graduate`) ou evadiu (`Dropout`).

## 👤 Autor

Mateus Adans Peixoto Silva
