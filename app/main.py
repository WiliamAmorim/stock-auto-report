from data_collector import coletar_multiplas_acoes
from services.metrics import calcular_dividendos_12m, calcular_dy_ttm, calcular_variacao_12m, obter_historico_12m
import yfinance as yf
from services.charts import gerar_grafico_preco_12m, gerar_grafico_barras_mensal, gerar_grafico_preco_12m_profissional, gerar_grafico_dy_vs_variacao
import sys
import pandas as pd
from services.report import gerar_relatorio_ppt
import os

def obter_parametros():
    if len(sys.argv) < 3:
        print("Uso:")
        print('python app/main.py PETR4.SA,VALE3.SA,ITUB4.SA "Nome do Autor"')
        sys.exit(1)

    autor = sys.argv[-1]

    # string com tickers
    tickers_str = sys.argv[1]

    # transformar em lista
    tickers = [t.strip() for t in tickers_str.split(",")]

    print("Tickers informados:", tickers)
    print("Autor:", autor)

    return tickers, autor

if __name__ == "__main__":
    os.makedirs("outputs/charts", exist_ok=True)
    os.makedirs("outputs/reports", exist_ok=True)

    tickers, autor = obter_parametros()

    resultados = []
    imagens_geradas = [] # para gerar o ptt
    for ticker in tickers:
        print("\n" + "=" * 50)
        print(f"Analisando {ticker}...")

        try:
            ticker_obj = yf.Ticker(ticker)

            historico_12m = obter_historico_12m(ticker_obj)
            preco_atual = historico_12m["Close"].iloc[-1]

            dividendos_12m = calcular_dividendos_12m(ticker_obj)
            dy_ttm = calcular_dy_ttm(preco_atual, dividendos_12m)
            variacao_12m = calcular_variacao_12m(historico_12m)

            arquivo = gerar_grafico_preco_12m_profissional(
                historico_12m,
                ticker,
                variacao_12m
            )

            resultados.append({
                "Ticker": ticker,
                "Preço Atual": round(preco_atual, 2),
                "Dividendos 12m": round(dividendos_12m, 2),
                "DY TTM (%)": round(dy_ttm, 2),
                "Variação 12m (%)": round(variacao_12m, 2)
            })
            imagens_geradas.append(arquivo) # pegando arquivo e inserindo na lista,. para gerar o ptt
            print(f"Gráfico salvo em: {arquivo}")
            print(f"Dividendos 12m: {dividendos_12m:.2f}")
            print(f"DY TTM: {dy_ttm:.2f}%")
            print(f"Variação 12m: {variacao_12m:.2f}%")
            print(f"Total de registros históricos: {len(historico_12m)}")

        except Exception as e:
            print(f"Erro ao processar {ticker}: {e}")

    df_resumo = pd.DataFrame(resultados)
    arquivo_disp = gerar_grafico_dy_vs_variacao(df_resumo)

    imagens_geradas.append(arquivo_disp)# ainda a ver com os arquivos gerados, para gerar o ptt
    print(f"Gráfico comparativo salvo: {arquivo_disp}")
    print(df_resumo)

    arquivo_ppt = gerar_relatorio_ppt(
        template_path="assets/template.pptx",
        imagens=imagens_geradas,
        tickers=tickers,
        autor=autor,
        df_resumo=df_resumo
    )
    

    print(f"PPT gerado com sucesso: {arquivo_ppt}")
