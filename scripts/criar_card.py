"""
========================================================================
CACD IA — Script Mestre (criar qualquer tipo de card)
========================================================================

Cria QUALQUER tipo de card em segundos, no padrão da marca.

NOVO: agora todos os cards aceitam o parâmetro `esquema`:
  - "azul"    → fundo azul-marinho (padrão da marca)
  - "laranja" → fundo laranja (CTAs e quebras)
  - "creme"   → fundo creme (variação editorial)

Você pode alternar esquemas para criar variação visual sem perder
a identidade da marca.

TIPOS DISPONÍVEIS:
- "abertura"        → Capa de carrossel
- "conteudo"        → Card de meio (com destaque opcional)
- "cta"             → Call to action
- "story_pergunta"  → Story com pergunta
- "story_anuncio"   → Story de anúncio
- "story_oferta"    → Story de oferta com CTA

EXEMPLO:
    criar_card(
        tipo="abertura",
        nome_arquivo="meu_card",
        esquema="laranja",       # ← NOVO
        selo="COMPARATIVO",
        titulo_creme="Como estudar",
        titulo_laranja="para o CACD.",
        subtitulo="3 princípios.",
    )
========================================================================
"""

import os
import sys
from PIL import Image, ImageDraw, ImageFont

# Importa as definições da marca
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cacd_ia_marca import (
    NAVY_DEEP, NAVY_NIGHT, ORANGE, CREAM, CREAM_SOFT, MUTED,
    FONT_BOLD, FONT_MEDIUM,
    FORMATO_FEED, FORMATO_STORY,
    medir, quebrar_texto, desenhar_paragrafos,
    fundo_esquema, obter_esquema,
)


# ========================================================================
# PASTA DE SAÍDA
# ========================================================================

PASTA_KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PASTA_SAIDA = os.path.join(PASTA_KIT, "exemplos")
os.makedirs(PASTA_SAIDA, exist_ok=True)


# ========================================================================
# HELPERS DE DESENHO ADAPTATIVOS AO ESQUEMA
# ========================================================================

def _logo(draw, esq, x=60, y=60, tamanho=44):
    """Desenha logo CACD IA com a cor do esquema."""
    fonte = ImageFont.truetype(FONT_BOLD, tamanho)
    draw.text((x, y), "CACD IA", font=fonte, fill=esq["logo_cor"])


def _handle(draw, esq, formato):
    """Desenha @cacd.ia no rodapé com a cor do esquema."""
    largura, altura = formato
    if altura > 1500:
        y = altura - 70
        tamanho = 28
    else:
        y = altura - 65
        tamanho = 22
    fonte = ImageFont.truetype(FONT_BOLD, tamanho)
    draw.text((60, y), "@cacd.ia", font=fonte, fill=esq["handle_cor"])


def _arraste(draw, esq, formato):
    """Desenha 'ARRASTE >>' no canto inferior direito (apenas feed)."""
    largura, altura = formato
    fonte = ImageFont.truetype(FONT_BOLD, 22)
    texto = "ARRASTE"
    largura_texto, _ = medir(draw, texto, fonte)
    y = altura - 65
    x_texto = largura - 60 - largura_texto - 40
    cor = esq["arraste_cor"]
    draw.text((x_texto, y), texto, font=fonte, fill=cor)
    seta_x = largura - 60 - 30
    seta_y = y + 10
    triangulo1 = [(seta_x, seta_y), (seta_x, seta_y + 14),
                  (seta_x + 14, seta_y + 7)]
    triangulo2 = [(seta_x + 16, seta_y), (seta_x + 16, seta_y + 14),
                  (seta_x + 30, seta_y + 7)]
    draw.polygon(triangulo1, fill=cor)
    draw.polygon(triangulo2, fill=cor)


def _separador(draw, esq, x=60, y=0, comprimento=200, espessura=4):
    """Linha decorativa horizontal com cor do esquema."""
    draw.line([(x, y), (x + comprimento, y)], fill=esq["linha"], width=espessura)


# ========================================================================
# FUNÇÃO PRINCIPAL — CRIAR CARD
# ========================================================================

def criar_card(tipo, nome_arquivo, esquema="azul", **conteudo):
    """
    Cria um card no padrão visual da CACD IA.

    Parâmetros:
        tipo: tipo de card (abertura, conteudo, cta, story_*)
        nome_arquivo: nome do PNG de saída (sem extensão)
        esquema: "azul" (padrão), "laranja" ou "creme"
        **conteudo: campos do card (variam por tipo)
    """
    if tipo == "abertura":
        return _criar_abertura(nome_arquivo, esquema, **conteudo)
    elif tipo == "conteudo":
        return _criar_conteudo(nome_arquivo, esquema, **conteudo)
    elif tipo == "cta":
        return _criar_cta(nome_arquivo, esquema, **conteudo)
    elif tipo == "story_pergunta":
        return _criar_story_pergunta(nome_arquivo, esquema, **conteudo)
    elif tipo == "story_anuncio":
        return _criar_story_anuncio(nome_arquivo, esquema, **conteudo)
    elif tipo == "story_oferta":
        return _criar_story_oferta(nome_arquivo, esquema, **conteudo)
    else:
        raise ValueError(
            f"Tipo desconhecido: '{tipo}'. Tipos válidos: "
            f"abertura, conteudo, cta, story_pergunta, story_anuncio, story_oferta"
        )


# ========================================================================
# IMPLEMENTAÇÕES
# ========================================================================

def _criar_abertura(nome_arquivo, esquema, selo, titulo_creme, titulo_laranja, subtitulo):
    """
    Capa de carrossel.

    No esquema padrão "azul":
      - titulo_creme aparece em creme
      - titulo_laranja aparece em laranja
    Em outros esquemas, as cores se ajustam mas mantêm a hierarquia
    (titulo_creme = texto principal, titulo_laranja = destaque).
    """
    esq = obter_esquema(esquema)
    largura, altura = FORMATO_FEED
    img = fundo_esquema(largura, altura, esquema)
    draw = ImageDraw.Draw(img)

    _logo(draw, esq)

    # Selo
    fonte_selo = ImageFont.truetype(FONT_BOLD, 22)
    draw.text((60, 290), selo, font=fonte_selo, fill=esq["destaque"])

    # Título — duas cores (texto principal + destaque)
    fonte_titulo = ImageFont.truetype(FONT_BOLD, 100)
    linhas_principal = quebrar_texto(titulo_creme, fonte_titulo, draw, largura - 120)
    _, altura_linha = medir(draw, "Ág", fonte_titulo)
    gap = int(altura_linha * 1.1)

    y_atual = 360
    for linha in linhas_principal:
        draw.text((60, y_atual), linha, font=fonte_titulo, fill=esq["texto_principal"])
        y_atual += gap

    y_atual += 20
    linhas_destaque = quebrar_texto(titulo_laranja, fonte_titulo, draw, largura - 120)
    for linha in linhas_destaque:
        draw.text((60, y_atual), linha, font=fonte_titulo, fill=esq["destaque"])
        y_atual += gap

    # Separador
    _separador(draw, esq, x=60, y=y_atual + 40, comprimento=200, espessura=5)

    # Subtítulo
    fonte_sub = ImageFont.truetype(FONT_MEDIUM, 42)
    desenhar_paragrafos(draw, subtitulo, fonte_sub, esq["texto_principal"],
                        60, y_atual + 100, largura - 120,
                        espacamento_linha=1.2)

    _handle(draw, esq, FORMATO_FEED)
    _arraste(draw, esq, FORMATO_FEED)

    caminho = os.path.join(PASTA_SAIDA, f"{nome_arquivo}.png")
    img.save(caminho)
    return caminho


def _criar_conteudo(nome_arquivo, esquema, numerador, titulo, corpo, destaque=None):
    """Card de conteúdo. Pode ter caixa de destaque opcional na base."""
    esq = obter_esquema(esquema)
    largura, altura = FORMATO_FEED
    img = fundo_esquema(largura, altura, esquema)
    draw = ImageDraw.Draw(img)

    _logo(draw, esq)

    # Numerador
    fonte_num = ImageFont.truetype(FONT_BOLD, 22)
    draw.text((60, 200), numerador, font=fonte_num, fill=esq["destaque"])

    # Título
    fonte_titulo = ImageFont.truetype(FONT_BOLD, 64)
    linhas_titulo = quebrar_texto(titulo, fonte_titulo, draw, largura - 120)
    _, altura_titulo = medir(draw, "Ág", fonte_titulo)
    gap = int(altura_titulo * 1.1)
    for i, linha in enumerate(linhas_titulo):
        draw.text((60, 260 + i * gap), linha, font=fonte_titulo,
                  fill=esq["texto_principal"])
    titulo_fim = 260 + len(linhas_titulo) * gap

    # Separador
    _separador(draw, esq, x=60, y=titulo_fim + 40, comprimento=120)

    # Corpo
    fonte_corpo = ImageFont.truetype(FONT_MEDIUM, 36)
    desenhar_paragrafos(draw, corpo, fonte_corpo, esq["texto_secundario"],
                        60, titulo_fim + 90, largura - 120)

    # Caixa de destaque (opcional)
    if destaque:
        box_y = 1080
        box_h = 180
        draw.rectangle([60, box_y, largura - 60, box_y + box_h],
                       fill=esq["caixa_destaque_fundo"])
        fonte_destaque = ImageFont.truetype(FONT_BOLD, 40)
        linhas_destaque = quebrar_texto(destaque, fonte_destaque, draw, largura - 200)
        _, altura_destaque = medir(draw, "Ág", fonte_destaque)
        gap_destaque = int(altura_destaque * 1.15)
        total_h = len(linhas_destaque) * gap_destaque
        y_inicio = box_y + (box_h - total_h) // 2
        for i, linha in enumerate(linhas_destaque):
            largura_linha, _ = medir(draw, linha, fonte_destaque)
            draw.text(((largura - largura_linha) // 2, y_inicio + i * gap_destaque),
                      linha, font=fonte_destaque, fill=esq["caixa_destaque_texto"])

    _handle(draw, esq, FORMATO_FEED)
    _arraste(draw, esq, FORMATO_FEED)

    caminho = os.path.join(PASTA_SAIDA, f"{nome_arquivo}.png")
    img.save(caminho)
    return caminho


def _criar_cta(nome_arquivo, esquema, titulo, subtitulo, cta="Link na bio"):
    """Card de CTA (call to action)."""
    # No CTA, o esquema padrão é "laranja" (essa era a regra antiga).
    # Se o usuário não passou esquema explícito, usa laranja.
    if esquema == "azul":
        esquema = "laranja"  # CTA tradicional fica em laranja
    esq = obter_esquema(esquema)
    largura, altura = FORMATO_FEED
    img = fundo_esquema(largura, altura, esquema)
    draw = ImageDraw.Draw(img)

    _logo(draw, esq)

    # Título grande
    fonte_titulo = ImageFont.truetype(FONT_BOLD, 100)
    linhas = quebrar_texto(titulo, fonte_titulo, draw, largura - 120)
    _, altura_linha = medir(draw, "Ág", fonte_titulo)
    gap = int(altura_linha * 1.1)
    y_inicio = 400
    for i, linha in enumerate(linhas):
        draw.text((60, y_inicio + i * gap), linha, font=fonte_titulo,
                  fill=esq["texto_principal"])
    titulo_fim = y_inicio + len(linhas) * gap

    # Separador
    draw.line([(60, titulo_fim + 60), (260, titulo_fim + 60)],
              fill=esq["linha"], width=5)

    # Subtítulo
    fonte_sub = ImageFont.truetype(FONT_MEDIUM, 42)
    desenhar_paragrafos(draw, subtitulo, fonte_sub, esq["texto_principal"],
                        60, titulo_fim + 120, largura - 120)

    # CTA com seta triangular
    fonte_cta = ImageFont.truetype(FONT_BOLD, 52)
    draw.text((60, 1100), cta, font=fonte_cta, fill=esq["texto_principal"])
    largura_cta, _ = medir(draw, cta, fonte_cta)
    seta_x = 60 + largura_cta + 24
    seta_y = 1100 + 22
    triangulo = [(seta_x, seta_y), (seta_x, seta_y + 30),
                 (seta_x + 30, seta_y + 15)]
    draw.polygon(triangulo, fill=esq["texto_principal"])

    _handle(draw, esq, FORMATO_FEED)

    caminho = os.path.join(PASTA_SAIDA, f"{nome_arquivo}.png")
    img.save(caminho)
    return caminho


def _criar_story_pergunta(nome_arquivo, esquema, pergunta):
    """Story limpo com pergunta no terço superior."""
    esq = obter_esquema(esquema)
    largura, altura = FORMATO_STORY
    img = fundo_esquema(largura, altura, esquema)
    draw = ImageDraw.Draw(img)

    fonte_pergunta = ImageFont.truetype(FONT_BOLD, 88)
    linhas = quebrar_texto(pergunta, fonte_pergunta, draw, largura - 120)
    _, altura_linha = medir(draw, "Ág", fonte_pergunta)
    gap = int(altura_linha * 1.15)

    altura_total = len(linhas) * gap
    y_inicio = (altura // 2) - altura_total - 100

    for i, linha in enumerate(linhas):
        draw.text((60, y_inicio + i * gap), linha, font=fonte_pergunta,
                  fill=esq["destaque"])

    caminho = os.path.join(PASTA_SAIDA, f"{nome_arquivo}.png")
    img.save(caminho)
    return caminho


def _criar_story_anuncio(nome_arquivo, esquema, selo, titulo_creme, titulo_laranja, corpo):
    """Story vertical com anúncio."""
    esq = obter_esquema(esquema)
    largura, altura = FORMATO_STORY
    img = fundo_esquema(largura, altura, esquema)
    draw = ImageDraw.Draw(img)

    _logo(draw, esq, tamanho=56)

    # Selo
    fonte_selo = ImageFont.truetype(FONT_BOLD, 28)
    draw.text((60, 380), selo, font=fonte_selo, fill=esq["destaque"])

    # Título dividido em duas cores
    fonte_titulo = ImageFont.truetype(FONT_BOLD, 96)
    _, altura_linha = medir(draw, "Ág", fonte_titulo)
    gap = int(altura_linha * 1.1)

    y_atual = 460
    linhas_principal = quebrar_texto(titulo_creme, fonte_titulo, draw, largura - 120)
    for linha in linhas_principal:
        draw.text((60, y_atual), linha, font=fonte_titulo, fill=esq["texto_principal"])
        y_atual += gap

    linhas_destaque = quebrar_texto(titulo_laranja, fonte_titulo, draw, largura - 120)
    for linha in linhas_destaque:
        draw.text((60, y_atual), linha, font=fonte_titulo, fill=esq["destaque"])
        y_atual += gap

    # Separador
    _separador(draw, esq, x=60, y=y_atual + 40, comprimento=200)

    # Corpo
    fonte_corpo = ImageFont.truetype(FONT_MEDIUM, 44)
    desenhar_paragrafos(draw, corpo, fonte_corpo, esq["texto_principal"],
                        60, y_atual + 100, largura - 120,
                        espacamento_linha=1.35)

    _handle(draw, esq, FORMATO_STORY)

    caminho = os.path.join(PASTA_SAIDA, f"{nome_arquivo}.png")
    img.save(caminho)
    return caminho


def _criar_story_oferta(nome_arquivo, esquema, pergunta, instrucao, nota=None):
    """Story de oferta com CTA."""
    esq = obter_esquema(esquema)
    largura, altura = FORMATO_STORY
    img = fundo_esquema(largura, altura, esquema)
    draw = ImageDraw.Draw(img)

    _logo(draw, esq, tamanho=56)

    # Pergunta em destaque
    fonte_pergunta = ImageFont.truetype(FONT_BOLD, 86)
    linhas = quebrar_texto(pergunta, fonte_pergunta, draw, largura - 120)
    _, altura_linha = medir(draw, "Ág", fonte_pergunta)
    gap = int(altura_linha * 1.15)
    y_inicio = 440
    for i, linha in enumerate(linhas):
        draw.text((60, y_inicio + i * gap), linha, font=fonte_pergunta,
                  fill=esq["destaque"])
    pergunta_fim = y_inicio + len(linhas) * gap

    # Separador
    _separador(draw, esq, x=60, y=pergunta_fim + 60, comprimento=200)

    # Instrução
    fonte_inst = ImageFont.truetype(FONT_BOLD, 60)
    altura_inst = desenhar_paragrafos(draw, instrucao, fonte_inst,
                                       esq["texto_principal"],
                                       60, pergunta_fim + 140, largura - 120,
                                       espacamento_linha=1.2)

    # Nota
    if nota:
        fonte_nota = ImageFont.truetype(FONT_MEDIUM, 36)
        draw.text((60, pergunta_fim + 140 + altura_inst + 60),
                  nota, font=fonte_nota, fill=esq["texto_secundario"])

    _handle(draw, esq, FORMATO_STORY)

    caminho = os.path.join(PASTA_SAIDA, f"{nome_arquivo}.png")
    img.save(caminho)
    return caminho


# ========================================================================
# EXEMPLOS
# ========================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("CACD IA — Criando exemplos com os 3 esquemas de cor")
    print("=" * 60)

    # Esquema AZUL (padrão)
    print("\n[1/3] Capa em ESQUEMA AZUL...")
    criar_card(
        tipo="abertura", nome_arquivo="exemplo_capa_azul",
        esquema="azul",
        selo="MÉTODO DE ESTUDO",
        titulo_creme="Como estudar",
        titulo_laranja="para o CACD.",
        subtitulo="3 princípios que fazem diferença na preparação.",
    )

    # Esquema LARANJA
    print("[2/3] Capa em ESQUEMA LARANJA...")
    criar_card(
        tipo="abertura", nome_arquivo="exemplo_capa_laranja",
        esquema="laranja",
        selo="MÉTODO DE ESTUDO",
        titulo_creme="Como estudar",
        titulo_laranja="para o CACD.",
        subtitulo="3 princípios que fazem diferença na preparação.",
    )

    # Esquema CREME
    print("[3/3] Capa em ESQUEMA CREME...")
    criar_card(
        tipo="abertura", nome_arquivo="exemplo_capa_creme",
        esquema="creme",
        selo="MÉTODO DE ESTUDO",
        titulo_creme="Como estudar",
        titulo_laranja="para o CACD.",
        subtitulo="3 princípios que fazem diferença na preparação.",
    )

    print("\n" + "=" * 60)
    print("Pronto. 3 capas (uma de cada esquema) criadas em /exemplos/")
    print("=" * 60)
