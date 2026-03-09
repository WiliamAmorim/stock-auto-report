import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta


def coletar_dados_acao(ticker_codigo):
    ticker = yf.Ticker(ticker_codigo)
    info = ticker.info

    # Preço atual
    preco_atual = info.get("currentPrice")

    # Dividend yield da API
    dy_api = info.get("dividendYield")

    # P/L
    pl = info.get("trailingPE")

    # Market Cap
    market_cap = info.get("marketCap")

    # Setor
    setor = info.get("sector")

    # Nome empresa
    nome = info.get("longName")

    # Histórico de preços últimos 12 meses
    hoje = datetime.today()
    um_ano_atras = hoje - timedelta(days=365)

    historico = ticker.history(start=um_ano_atras, end=hoje)

    if not historico.empty:
        preco_inicio = historico["Close"].iloc[0]
        preco_fim = historico["Close"].iloc[-1]
        variacao_12m = ((preco_fim - preco_inicio) / preco_inicio) * 100
    else:
        variacao_12m = None

    # Dividendos últimos 12 meses
    dividendos = ticker.dividends

    if not dividendos.empty:
        dividendos.index = dividendos.index.tz_localize(None)
        dividendos_12m = dividendos[dividendos.index >= um_ano_atras].sum()
    else:
        dividendos_12m = 0

    # DY calculado por nós
    if preco_atual and dividendos_12m:
        dy_calculado = dividendos_12m / preco_atual
    else:
        dy_calculado = None

    return {
        "ticker": ticker_codigo,
        "empresa": nome,
        "setor": setor,
        "preco_atual": preco_atual,
        "dividend_yield_api": dy_api,
        "dividend_yield_calculado": dy_calculado,
        "pl": pl,
        "market_cap": market_cap,
        "dividendos_12m": dividendos_12m,
        "variacao_12m_percent": variacao_12m
    }


def coletar_multiplas_acoes(lista_tickers):
    dados = []

    for t in lista_tickers:
        print(f"Coletando dados de {t}...")
        dados.append(coletar_dados_acao(t))

    return dados