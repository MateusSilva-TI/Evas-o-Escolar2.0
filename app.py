import pandas as pd
import streamlit as st
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# =====================================================================
# 1. CARREGAR E TREINAR O MODELO
# =====================================================================
@st.cache_resource
def treinar_modelo():
    df = pd.read_csv('./dados/data.csv', sep=';')
    df_model = df[df['Target'].isin(['Dropout', 'Graduate'])].copy()
    df_model['Target'] = df_model['Target'].map({'Graduate': 0, 'Dropout': 1})

    X = df_model.drop(columns=['Target'])
    y = df_model['Target']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = RandomForestClassifier(random_state=42)
    model.fit(X_train, y_train)
    return model, X_test

model, X_test = treinar_modelo()

# =====================================================================
# 2. CALCULAR RISCOS
# =====================================================================
probabilidades = model.predict_proba(X_test)[:, 1]

df_risco = pd.DataFrame({
    'ID_Aluno': range(1, len(X_test) + 1),
    'Probabilidade_Evasao': probabilidades
})

def definir_risco(prob):
    if prob < 0.30:
        return 'Baixo Risco'
    elif prob < 0.70:
        return 'Médio Risco'
    else:
        return 'Alto Risco'

df_risco['Nivel_Risco'] = df_risco['Probabilidade_Evasao'].apply(definir_risco)

# =====================================================================
# 3. INTERFACE
# =====================================================================
st.title('Sistema de Alerta — Risco de Evasão')

# Cards de resumo
col1, col2, col3 = st.columns(3)
col1.metric('✅ Baixo Risco', (df_risco['Nivel_Risco'] == 'Baixo Risco').sum())
col2.metric('⚠️ Médio Risco', (df_risco['Nivel_Risco'] == 'Médio Risco').sum())
col3.metric('🚨 Alto Risco',  (df_risco['Nivel_Risco'] == 'Alto Risco').sum())

st.divider()

# Filtros
filtro = st.selectbox('Filtrar por nível:', ['Todos', 'Baixo Risco', 'Médio Risco', 'Alto Risco'])
ordenar = st.selectbox('Ordenar por:', ['ID', 'Maior risco primeiro', 'Menor risco primeiro'])

df_filtrado = df_risco if filtro == 'Todos' else df_risco[df_risco['Nivel_Risco'] == filtro]

if ordenar == 'Maior risco primeiro':
    df_filtrado = df_filtrado.sort_values('Probabilidade_Evasao', ascending=False)
elif ordenar == 'Menor risco primeiro':
    df_filtrado = df_filtrado.sort_values('Probabilidade_Evasao', ascending=True)
else:
    df_filtrado = df_filtrado.sort_values('ID_Aluno')

# Tabela com cores
def colorir_linha(row):
    if row['Nível de Risco'] == 'Alto Risco':
        cor = 'background-color: #3d0f0f; color: #f87171'
    elif row['Nível de Risco'] == 'Médio Risco':
        cor = 'background-color: #3d2e00; color: #fbbf24'
    else:
        cor = 'background-color: #0d2e1a; color: #4ade80'
    return [cor] * len(row)

df_display = df_filtrado.copy()
df_display['Probabilidade_Evasao'] = df_display['Probabilidade_Evasao'].apply(lambda x: f'{x:.0%}')
df_display.columns = ['ID', 'Probabilidade', 'Nível de Risco']

st.dataframe(
    df_display.style.apply(colorir_linha, axis=1),
    use_container_width=True,
    hide_index=True
)


#Rodar o app no terminal:
#pip install streamlit scikit-learn pandas -> python -m streamlit run app.pypython -m streamlit run app.py