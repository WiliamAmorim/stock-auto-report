📊 Stock Auto Report

[![Docker Hub](https://img.shields.io/badge/dockerhub-wiliamamorim%2Fstock--auto--report-blue?logo=docker)](https://hub.docker.com/r/wiliamamorim/stock-auto-report) 
![Python](https://img.shields.io/badge/python-3.11-blue?logo=python) 
![Status](https://img.shields.io/badge/status-active-success) 
![License](https://img.shields.io/badge/license-MIT-green)

---

Gerador automático de relatórios de ações brasileiras utilizando dados de mercado.

O projeto analisa 5 ativos, gera gráficos e cria automaticamente um relatório profissional em PowerPoint contendo:

- Preço atual

- Dividendos dos últimos 12 meses

- Dividend Yield (TTM)

- Variação de preço em 12 meses

- Gráficos individuais

- Gráfico comparativo entre ativos

- Tudo isso pode ser executado localmente ou via Docker.

---

📊 Exemplo de Informações Geradas

Para cada ativo analisado:

| Métrica        | Descrição                      |
| -------------- | ------------------------------ |
| Preço Atual    | Último preço disponível        |
| Dividendos 12m | Soma dos dividendos pagos      |
| Dividend Yield | Percentual de retorno          |
| Variação 12m   | Performance anual              |
| Gráficos       | Evolução de preço e dividendos |

Além disso o relatório inclui um gráfico comparativo entre ativos.

---

🚀 Tecnologias Utilizadas

- Python 3.11

- pandas

- yfinance

- matplotlib

- python-pptx

- python-dotenv

- Docker

- Docker Compose

---

📦 Estrutura do Projeto
```
stock_auto_report
│
├── app
│   ├── main.py
│   ├── data_collector.py
│   ├── services
│   │   ├── analysis.py
│   │   ├── charts.py
│   │   └── report.py
│
├── assets
│   ├── logo.png
│   └── template.pptx
│
├── outputs
│
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```
---

⚙️ Configuração

Crie um arquivo .env na raiz do projeto.

Exemplo:
```
TICKERS=PETR4.SA,VALE3.SA,BBAS3.SA,ITUB4.SA,WEGE3.SA
AUTHOR=Nome do Usuário
```
▶️ Executando com Docker Compose

Primeiro clone o repositório:

git clone https://github.com/wiliamamorim/stock-auto-report.git

cd stock-auto-report

Execute:

docker compose up

O relatório será gerado automaticamente.

📂 Estrutura esperada para execução
```
project
│
├── docker-compose.yml
├── .env
├── logo.png
└── outputs
📄 Resultado
```
Após execução, os arquivos serão gerados em:

outputs/

Incluindo:
```
outputs/charts/
outputs/reports/
```
Exemplo de relatório gerado:

Relatorio_Acoes_2025-03-07.pptx

---

🐳 Executando diretamente via Docker

Também é possível executar diretamente usando a imagem do Docker Hub:

docker run --rm \
-v "$(pwd)/logo.png:/assets/logo.png" \
-v "$(pwd)/outputs:/app/outputs" \
wiliamamorim/stock-auto-report \
PETR4.SA,VALE3.SA,BBAS3.SA,ITUB4.SA,WEGE3.SA "Nome do Usuário"

---

📈 Exemplo de Execução

Durante a execução o sistema apresenta logs informativos:

Analisando PETR4.SA...
Dividendos 12m: 3.28
DY TTM: 7.79%
Variação 12m: 36.88%

Ao final o relatório PowerPoint é gerado automaticamente.

--- 
## 🎬 Demo

![Demo](docs/demo.gif)

Versão em alta qualidade: [Download do vídeo](docs/demo.mp4)

---

🎯 Objetivos do Projeto

- Este projeto foi desenvolvido com foco em:

- automação de análise financeira

- geração de relatórios automatizados

- arquitetura modular em Python

- uso de containers com Docker

- reprodutibilidade de ambiente

---

📌 Possíveis melhorias futuras

- exportação para PDF

- envio automático por e-mail

- integração com Telegram

- dashboard interativo

- suporte a outros mercados

---

📜 Licença

Este projeto está licenciado sob a licença MIT.

---

👨‍💻 Autor

Desenvolvido por Wiliam Amorim

⭐ Se este projeto foi útil, considere dar uma estrela no repositório, obrigado!