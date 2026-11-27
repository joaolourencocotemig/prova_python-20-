import streamlit as st
import pandas as pd
import plotly.express as px

#PROFESSORA NAO SEI FAZER GRAFICO DE PIZZA, ME FERREI

st.set_page_config(page_title="Frota de Veículos", layout="wide", page_icon="🚛")

@st.cache_data
def carregar_dados(caminho_arquivo):
    df = pd.read_csv(caminho_arquivo, sep=",", encoding="utf-8", decimal=",")
    df.columns = df.columns.str.strip()
    df = df.dropna(subset=["id_municipio_nome"])
    df = df[df["id_municipio_nome"].astype(str).str.strip() != ""]
    df["quantidade"] = pd.to_numeric(df["quantidade"], errors="coerce").fillna(0)
    return df

caminho_arquivo = r"H:\prova_python(20)\numero_veiculos.csv"

try:
    df = carregar_dados(caminho_arquivo)

    st.sidebar.header("🔍 Filtros")
    municipios_disponiveis = sorted(df["id_municipio_nome"].unique().tolist())

    municipio_selecionado = st.sidebar.selectbox(
        "Selecione o Município principal (Tabela):",
        municipios_disponiveis
    )

    st.title("📊 Frota de veículos por município")
    st.header("Análise da quantidade de veículos por tipo e localidade.")


    df_tabela = df[df["id_municipio_nome"] == municipio_selecionado]

    municipios_alvo = ["betim", "contagem", "belo horizonte"]
    df_grafico = df[df["id_municipio_nome"].astype(str).str.strip().str.lower().isin(municipios_alvo)]

    if not df_tabela.empty:
        st.subheader(f"📋 Dados em Tabela ({municipio_selecionado})")
        st.dataframe(
            df_tabela[["id_municipio_nome", "tipo_veiculo", "quantidade"]].reset_index(drop=True),
            use_container_width=True
        )
    else:
        st.warning("Nenhum dado encontrado para o município selecionado na tabela.")

    st.markdown("---")
    st.subheader("📈 Gráfico Comparativo: Betim, Contagem e Belo Horizonte")

#PROFESSORA NAO SEI FAZER GRAFICO DE PIZZA, ME FERREI

    if not df_grafico.empty:
        fig_bar = px.bar(
            df_grafico,
            x="tipo_veiculo",
            y="quantidade",
            color="id_municipio_nome",
            barmode="group",
            title="Quantidade de Veículos por Tipo (RMBH)",
            labels={
                "quantidade": "Quantidade de Veículos",
                "tipo_veiculo": "Tipo de Veículo",
                "id_municipio_nome": "Município"
            }
        )
        st.plotly_chart(fig_bar, use_container_width=True)
    else:
        st.warning("Nenhum dado encontrado para Betim, Contagem ou Belo Horizonte na base de dados.")

except FileNotFoundError:
    st.error(f"Arquivo não encontrado no caminho: {caminho_arquivo}")
except Exception as e:
    st.error(f"Erro ao processar os dados: {e}")
    st.info("Verifique se o separador do CSV é realmente ',' e se os nomes das colunas batem com o esperado.")
