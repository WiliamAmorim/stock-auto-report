from pptx import Presentation
import os
from pptx.util import Inches, Pt
from datetime import datetime

def gerar_capa(prs, tickers, autor):
    # Inserir logo
    slide = prs.slides[0]
    largura_slide = prs.slide_width
    logo_usuario = "/assets/logo.png"
    logo_padrao = "assets/logo.png"

    logo_path = logo_usuario if os.path.exists(logo_usuario) else logo_padrao
    inserir_logo(slide, logo_path, largura_slide)
    # ---------

    slide = prs.slides[0]
    largura_slide = prs.slide_width
    margem_lateral = largura_slide * 0.30
    largura_texto = largura_slide * 0.80
    top = Inches(1.5)

    caixa = slide.shapes.add_textbox(
        margem_lateral,
        top,
        largura_texto,
        Inches(4)
    )

    tf = caixa.text_frame
    tf.clear()

    ativos = "\n     • ".join([t.replace(".SA", "") for t in tickers])
    
    texto = f"""
    Stock Auto Report

    Relatório de Análise de Ações

    Ativos:
     • {ativos}


    """

    tf.text = texto
    for i, p in enumerate(tf.paragraphs):
        if i == 0:  # título principal
            p.font.size = Pt(50)
            p.font.bold = True
        elif i == 1:  # subtítulo
            p.font.size = Pt(36)
            p.font.bold = True
        else:  # restante do conteúdo
            p.font.size = Pt(28)
            #p.font.bold = True
    
    # Rodapé institucional
    from pptx.enum.text import PP_ALIGN
    margem_esquerda = prs.slide_width * 0.05
    margem_direita = prs.slide_width * 0.028
    largura_rodape = prs.slide_width - margem_esquerda - margem_direita

    rodape = slide.shapes.add_textbox(
        margem_esquerda,
        prs.slide_height - Inches(0.8),
        largura_rodape,
        Inches(0.6)
    )

    tf_rodape = rodape.text_frame
    tf_rodape.word_wrap = True

    tf_rodape.text = (
        f"Fonte de dados: Yahoo Finance | "
        f"Gerado automaticamente por Stock Auto Report | "
        f"Autor: {autor} | "
        f"{datetime.today().strftime('%d/%m/%Y')}"
    )
    p = tf_rodape.paragraphs[0]
    p.font.size = Pt(20)
    p.alignment = PP_ALIGN.RIGHT

def gerar_relatorio_ppt(template_path, imagens, tickers, autor, df_resumo):

    prs = Presentation(template_path)

    # GERAR CAPA
    gerar_capa(prs, tickers, autor)

    slide_width = prs.slide_width
    slide_height = prs.slide_height

    for i, imagem in enumerate(imagens):

        slide_index = i + 1
        slide = prs.slides[slide_index]

        largura_img = slide_width * 0.95

        pic = slide.shapes.add_picture(imagem, 0, 0, width=largura_img)

        pic.left = int((slide_width - pic.width) / 2)
        pic.top = int((slide_height - pic.height) / 2)

    data_hoje = datetime.today().strftime("%Y-%m-%d")
    nome_saida = f"outputs/reports/Relatorio_final_{data_hoje}.pptx"
    
    gerar_slide_resumo(prs, df_resumo)
    gerar_slide_encerramento(prs, autor)
    prs.save(nome_saida)

    return nome_saida

def inserir_logo(slide, logo_path, slide_width):
    altura_max = Inches(1.5)
    left = slide_width * 0.87   # 87% da margem esquerda
    top = Inches(0.5)
    slide.shapes.add_picture(
        logo_path,
        left,
        top,
        height=altura_max
    )


def gerar_slide_resumo(prs, df_resumo):

    slide = prs.slides[7]  # usa o slide 8 existente

    maior_val = df_resumo.loc[df_resumo["Variação 12m (%)"].idxmax()]
    maior_dy = df_resumo.loc[df_resumo["DY TTM (%)"].idxmax()]
    menor_val = df_resumo.loc[df_resumo["Variação 12m (%)"].idxmin()]
    menor_dy = df_resumo.loc[df_resumo["DY TTM (%)"].idxmin()]

    texto = f"""
Resumo da Análise

📈 Maior valorização (12 meses)
       {maior_val['Ticker']} ({maior_val['Variação 12m (%)']:.2f}%)

💰 Maior Dividend Yield
       {maior_dy['Ticker']} ({maior_dy['DY TTM (%)']:.2f}%)

📉 Menor desempenho
       {menor_val['Ticker']} ({menor_val['Variação 12m (%)']:.2f}%)

💸 Menor Dividend Yield
       {menor_dy['Ticker']} ({menor_dy['DY TTM (%)']:.2f}%)

📊 Quantidade de ativos analisados
       {len(df_resumo)}
"""

    caixa = slide.shapes.add_textbox(
        prs.slide_width * 0.30,
        Inches(1.5),
        prs.slide_width * 0.80,
        Inches(3)
    )

    tf = caixa.text_frame
    tf.text = texto

    for i, p in enumerate(tf.paragraphs):
        if i == 0 or i == 1:
            p.font.size = Pt(40)
            p.font.bold = True
        else:
            p.font.size = Pt(24)


def gerar_slide_encerramento(prs, autor):

    slide = prs.slides[8]  # slide 9 do template

    texto = f"""
Encerramento

Relatório gerado automaticamente por
Stock Auto Report

Fonte de dados
Yahoo Finance

Autor
{autor}

Data de geração
{datetime.today().strftime('%d/%m/%Y')}
"""

    caixa = slide.shapes.add_textbox(
        prs.slide_width * 0.30,
        Inches(1.5),
        prs.slide_width * 0.80,
        Inches(3)
    )

    tf = caixa.text_frame
    tf.text = texto

    for i, p in enumerate(tf.paragraphs):

        if i == 0:  # título
            p.font.size = Pt(44)
            p.font.bold = True

        else:
            p.font.size = Pt(26)