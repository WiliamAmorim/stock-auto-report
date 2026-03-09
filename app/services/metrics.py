import yfinance as yf
from datetime import datetime, timedelta


def calcular_dividendos_12m(ticker: yf.Ticker) -> float:
    """
    Soma os dividendos pagos nos últimos 12 meses.
    """
    hoje = datetime.now()
    inicio = hoje - timedelta(days=365)

    historico = ticker.history(start=inicio, end=hoje)
    dividendos = historico["Dividends"]

    total_dividendos = dividendos.sum()

    return float(total_dividendos)

def calcular_dy_ttm(preco_atual: float, dividendos_12m: float) -> float:
    """
    Calcula Dividend Yield TTM em percentual.
    """
    if preco_atual == 0:
        return 0.0

    dy = (dividendos_12m / preco_atual) * 100

    return round(dy, 2)

def calcular_variacao_12m(historico) -> float:
    """
    Calcula variação percentual usando histórico já carregado.
    """
    if historico.empty:
        return 0.0

    preco_inicial = historico["Close"].iloc[0]
    preco_final = historico["Close"].iloc[-1]

    variacao = ((preco_final - preco_inicial) / preco_inicial) * 100

    return round(variacao, 2)

def obter_historico_12m(ticker: yf.Ticker):
    """
    Retorna histórico completo de 12 meses.
    """
    historico = ticker.history(period="1y")
    return historico