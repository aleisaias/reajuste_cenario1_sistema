import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
from matplotlib.patches import Patch

# Função para plotar gráfico
def plot_exercicio_por_marca(df, destaque="ÂNIMA BR"):
    df = df.copy()

    # Converte strings "11,0%" para float (11.0)
    df["Guidance"] = (
        df["Guidance"].astype(str).str.replace("%", "").str.replace(",", ".").astype(float)
    )
    df["Exercicio"] = (
        df["Exercicio"].astype(str).str.replace("%", "").str.replace(",", ".").astype(float)
    )

    # Ordenação (Exercício decrescente)
    df_sorted = df.sort_values("Exercicio", ascending=False)
    if destaque in df_sorted["Marca"].values:
        linha_dest = df_sorted[df_sorted["Marca"] == destaque]
        resto = df_sorted[df_sorted["Marca"] != destaque]
        df_plot = pd.concat([linha_dest, resto], ignore_index=True)
    else:
        df_plot = df_sorted.reset_index(drop=True)

    # Cores
    cor_destaque = "#3F0071"  # roxo escuro
    cor_geral = "#7C4DFF"     # lilás
    colors = [cor_destaque if m == destaque else cor_geral for m in df_plot["Marca"]]

    # Plot
    fig, ax = plt.subplots(figsize=(12, 5))
    bars = ax.bar(df_plot["Marca"], df_plot["Exercicio"], color=colors, edgecolor="none")

    # Linha de referência (guidance, é igual para todos: 11.0)
    target_media = df["Guidance"].mean()
    ax.axhline(target_media, linestyle="--", color="black", linewidth=1)

    # Rótulos
    for bar, val in zip(bars, df_plot["Exercicio"]):
        ax.text(bar.get_x() + bar.get_width()/2,
                bar.get_height() + 0.15,
                f"{val:.1f}%", ha="center", va="bottom", fontsize=9)

    # Configurações
    ax.set_title("Exercício 1 por Marca (ordenado) vs Guidance", fontsize=12, weight="bold")
    ax.set_ylabel("Percentual (%)")
    ax.set_ylim(0, max(df_plot["Exercicio"].max(), target_media) * 1.20)

    ax.set_xticks(range(len(df_plot)))
    ax.set_xticklabels(df_plot["Marca"], rotation=90, ha="center", fontsize=9)

    # Legenda
    ax.legend(handles=[
        Patch(color=cor_geral, label="Exercício 1"),
        Patch(color=cor_destaque, label=f"Destaque: {destaque}"),
        Patch(facecolor="none", edgecolor="black", label="Guidance")
    ], loc="upper right", frameon=False)

    plt.tight_layout()
    st.pyplot(fig)


# ============================
# Dados da tabela
# ============================
dados = {
    "Marca": ["ÂNIMA BR","AGES","UNIFG - BA","UNF","UNP","FPB","UNIFG - PE","UAM","USJT","UNA","UNIBH","IBMR","FASEH",
              "MIL. CAMPOS","UNISUL","UNICURITIBA","UNISOCIESC","UNR","FAD"],
    "Guidance": ["11,0%"]*19,
    "Exercicio": ["11,0%","11,2%","11,5%","11,0%","9,6%","10,7%","10,9%","13,0%","11,0%","11,0%","11,2%","8,0%","11,2%",
                  "11,0%","11,0%","11,0%","11,0%","11,0%","11,0%"]
}

df = pd.DataFrame(dados)

# Criação do Streamlit
st.title('Análise de Exercício por Marca')
destaque = st.selectbox('Selecione a Marca de Destaque:', df['Marca'])
plot_exercicio_por_marca(df, destaque=destaque)
