import matplotlib.pyplot as plt
diretorio = "outputs/charts/"

def gerar_grafico_preco_12m(historico, ticker: str):
    """
    Gera gráfico de preço de fechamento dos últimos 12 meses
    e salva como imagem PNG.
    """

    plt.figure(figsize=(10, 5))

    plt.plot(historico.index, historico["Close"])

    plt.title(f"{ticker} - Preço de Fechamento (12 meses)")
    plt.xlabel("Data")
    plt.ylabel("Preço (R$)")

    plt.grid(True)

    nome_arquivo = f"{diretorio}{ticker}_12m.png"
    plt.savefig(nome_arquivo, bbox_inches="tight")
    plt.close()

    return nome_arquivo

def gerar_grafico_barras_mensal(historico, ticker: str):

    historico_mensal = historico.resample("M").last()

    plt.figure(figsize=(10, 5))
    plt.bar(historico_mensal.index, historico_mensal["Close"])

    plt.title(f"{diretorio}{ticker} - Preço Mensal (Últimos 12 meses)")
    plt.xlabel("Mês")
    plt.ylabel("Preço (R$)")

    plt.xticks(rotation=45)
    plt.tight_layout()

    nome_arquivo = f"{ticker}_12m_barras_mensal.png"
    plt.savefig(nome_arquivo)
    plt.close()

    return nome_arquivo

import matplotlib.pyplot as plt


def gerar_grafico_preco_12m_profissional(historico, ticker: str, variacao_12m: float):

    plt.figure(figsize=(12, 6))

    plt.plot(historico.index, historico["Close"], linewidth=2)

    min_price = historico["Close"].min()
    max_price = historico["Close"].max()
    preco_inicial = historico["Close"].iloc[0]
    ultimo_preco = historico["Close"].iloc[-1]

    plt.ylim(min_price * 0.98, max_price * 1.02)

    ultima_data = historico.index[-1]

    last_price = historico["Close"].iloc[-1]
    last_date = historico.index[-1]

    # Distâncias relativas
    range_total = max_price - min_price
    dist_to_max = abs(last_price - max_price)
    dist_to_min = abs(last_price - min_price)

    # Se estiver muito próximo da máxima
    if dist_to_max < range_total * 0.05:
        vertical_alignment = "top"
        y_offset = - (range_total * 0.03)

    # Se estiver muito próximo da mínima
    elif dist_to_min < range_total * 0.05:
        vertical_alignment = "bottom"
        y_offset = (range_total * 0.03)

    # Caso normal
    else:
        vertical_alignment = "bottom"
        y_offset = (range_total * 0.02)

    plt.scatter(last_date, last_price, s=80)

    plt.text(
        last_date,
        last_price + y_offset,
        f"Último: R$ {last_price:.2f}",
        verticalalignment=vertical_alignment
    )

    # Cálculo da amplitude
    amplitude = ((max_price - min_price) / min_price) * 100

    plt.title(
        f"{ticker} - Preço de Fechamento (12 meses)\nVariação no período: {variacao_12m:.2f}%",
        fontsize=14
    )

    # Encontrar mínima e máxima
    min_price = historico["Close"].min()
    max_price = historico["Close"].max()

    data_min = historico["Close"].idxmin()
    data_max = historico["Close"].idxmax()

    # Marcar mínima
    plt.scatter(data_min, min_price, s=80)
    plt.text(
        data_min,
        min_price,
        f"  Mín: R$ {min_price:.2f}",
        verticalalignment="top"
    )

    # Marcar máxima
    plt.scatter(data_max, max_price, s=80)
    plt.text(
        data_max,
        max_price,
        f"  Máx: R$ {max_price:.2f}",
        verticalalignment="bottom"
    )

    plt.xlabel("Data")
    plt.ylabel("Preço (R$)")
    plt.grid(alpha=0.3)

    # Rodapé informativo
    plt.figtext(0.40, 0.01, f"Mín: R$ {min_price:.2f}", ha="center", fontsize=9)
    plt.figtext(0.50, 0.01, f"Máx: R$ {max_price:.2f}", ha="center", fontsize=9)
    plt.figtext(0.60, 0.01, f"Amplitude: {amplitude:.2f}%", ha="center", fontsize=9)

    plt.tight_layout()

    nome_arquivo = f"{diretorio}{ticker}_12m_profissional.png"
    plt.savefig(nome_arquivo, dpi=300, bbox_inches="tight")
    plt.close()

    return nome_arquivo


def gerar_grafico_dy_vs_variacao(df_resumo, nome_arquivo=f"{diretorio}comparacao_dy_vs_variacao.png"):
    """
    Gera gráfico profissional de dispersão:
    DY (%) vs Variação 12m (%)
    """

    plt.figure(figsize=(12, 6))

    # Médias
    media_dy = df_resumo["DY TTM (%)"].mean()
    media_var = df_resumo["Variação 12m (%)"].mean()

    # Scatter principal
    plt.scatter(
        df_resumo["DY TTM (%)"],
        df_resumo["Variação 12m (%)"],
        s=180,
        alpha=0.8
    )

    # Rótulos dos tickers
    for _, row in df_resumo.iterrows():
        plt.text(
            row["DY TTM (%)"] + 0.1,
            row["Variação 12m (%)"] + 1,
            row["Ticker"],
            fontsize=9
        )

    # Linhas médias (criam quadrantes)
    plt.axhline(media_var, linestyle="--", alpha=0.4)
    plt.axvline(media_dy, linestyle="--", alpha=0.4)

    # Linha zero (importante visualmente)
    plt.axhline(0, linewidth=1)

    # Grid leve
    plt.grid(alpha=0.2)

    # Título e rótulos
    plt.title("Relação entre Dividend Yield e Variação 12 meses", fontsize=13)
    plt.xlabel("Dividend Yield TTM (%)")
    plt.ylabel("Variação 12 meses (%)")

    # Ajuste automático de margens
    plt.tight_layout()

    plt.savefig(nome_arquivo, dpi=300, bbox_inches="tight")
    plt.close()

    return nome_arquivo