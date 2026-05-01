"""
========================================================================
CACD IA — Identidade visual (módulo central)
========================================================================

Este arquivo contém TODA a identidade visual da marca:
- Paleta de cores oficial
- Caminhos das fontes
- Funções para criar fundos (azul-marinho e laranja)
- Funções utilitárias para texto e logo

Você NÃO precisa editar este arquivo (a não ser que queira mudar a
identidade visual da marca toda).

Os scripts em scripts/criar_*.py importam tudo daqui.
========================================================================
"""

import os
from PIL import Image, ImageDraw, ImageFont


# ========================================================================
# PALETA OFICIAL CACD IA
# ========================================================================
# Não altere essas cores a não ser que queira mudar a identidade da marca.

NAVY_DEEP = (30, 41, 64)          # #1E2940 — fundo principal
NAVY_NIGHT = (20, 27, 46)         # #141B2E — variante escura
NAVY_MEDIUM = (42, 53, 80)        # #2A3550 — variante média (boxes)
ORANGE = (225, 119, 31)           # #E1771F — laranja principal
ORANGE_DARK = (184, 93, 20)       # #B85D14 — laranja escuro (hover/padrão)
CREAM = (254, 234, 201)           # #FEEAC9 — texto sobre azul
CREAM_SOFT = (232, 213, 176)      # #E8D5B0 — texto secundário
MUTED = (138, 146, 166)           # #8A92A6 — cinza-azulado discreto


# ========================================================================
# CAMINHOS DAS FONTES
# ========================================================================
# As fontes Neuversa devem estar na pasta /fontes na raiz do kit.
# Caminho relativo ao arquivo deste módulo.

PASTA_KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PASTA_FONTES = os.path.join(PASTA_KIT, "fontes")

FONT_BOLD = os.path.join(PASTA_FONTES, "Neuversa-Bold.ttf")
FONT_MEDIUM = os.path.join(PASTA_FONTES, "Neuversa-Medium.ttf")
FONT_REGULAR = os.path.join(PASTA_FONTES, "Neuversa-Regular.ttf")


# ========================================================================
# FORMATOS PADRÃO
# ========================================================================

# Feed Instagram (carrossel) — 4:5 vertical (formato que mais performa)
FORMATO_FEED = (1080, 1350)

# Story / Reels — 9:16 vertical
FORMATO_STORY = (1080, 1920)

# Quadrado — caso precise
FORMATO_QUADRADO = (1080, 1080)


# ========================================================================
# FUNÇÕES UTILITÁRIAS
# ========================================================================

def medir(draw, texto, fonte):
    """Mede largura e altura de um texto na fonte especificada."""
    bbox = draw.textbbox((0, 0), texto, font=fonte)
    return bbox[2] - bbox[0], bbox[3] - bbox[1]


def quebrar_texto(texto, fonte, draw, largura_maxima):
    """Quebra texto em linhas para caber dentro da largura máxima."""
    palavras = texto.split()
    linhas = []
    atual = []
    for palavra in palavras:
        teste = " ".join(atual + [palavra])
        largura, _ = medir(draw, teste, fonte)
        if largura <= largura_maxima:
            atual.append(palavra)
        else:
            if atual:
                linhas.append(" ".join(atual))
            atual = [palavra]
    if atual:
        linhas.append(" ".join(atual))
    return linhas


def desenhar_paragrafos(draw, texto, fonte, cor, x, y, largura_max,
                         espacamento_linha=1.35, espacamento_paragrafo=0.7):
    """
    Desenha texto respeitando quebras de parágrafo.
    Use \\n\\n no texto para criar parágrafos separados.
    Retorna a altura total do bloco desenhado.
    """
    paragrafos = texto.split("\n\n")
    _, altura_linha = medir(draw, "Ág", fonte)
    gap = int(altura_linha * espacamento_linha)
    gap_paragrafo = int(altura_linha * espacamento_paragrafo)

    y_atual = y
    for indice, paragrafo in enumerate(paragrafos):
        linhas = quebrar_texto(paragrafo.strip(), fonte, draw, largura_max)
        for linha in linhas:
            draw.text((x, y_atual), linha, font=fonte, fill=cor)
            y_atual += gap
        if indice < len(paragrafos) - 1:
            y_atual += gap_paragrafo
    return y_atual - y


# ========================================================================
# ESQUEMAS DE COR
# ========================================================================
# A marca usa 3 esquemas. Cada um define quais cores ficam onde.
# Isso garante que cada card alterne visualmente sem perder identidade.

ESQUEMAS = {
    "azul": {
        "nome": "Azul-marinho",
        "fundo_cor": NAVY_DEEP,
        "padrao_cor_rgb": (225, 119, 31),
        "padrao_alpha_externo": 10,
        "padrao_alpha_interno": 8,
        "destaque": ORANGE,
        "texto_principal": CREAM,
        "texto_secundario": CREAM_SOFT,
        "linha": ORANGE,
        "caixa_destaque_fundo": ORANGE,
        "caixa_destaque_texto": NAVY_DEEP,
        "logo_cor": ORANGE,
        "handle_cor": CREAM_SOFT,
        "arraste_cor": ORANGE,
    },
    "laranja": {
        "nome": "Laranja",
        "fundo_cor": ORANGE,
        "padrao_cor_rgb": (184, 93, 20),
        "padrao_alpha_externo": 70,
        "padrao_alpha_interno": 60,
        "destaque": NAVY_DEEP,
        "texto_principal": NAVY_DEEP,
        "texto_secundario": NAVY_NIGHT,
        "linha": NAVY_DEEP,
        "caixa_destaque_fundo": NAVY_DEEP,
        "caixa_destaque_texto": ORANGE,
        "logo_cor": NAVY_DEEP,
        "handle_cor": NAVY_NIGHT,
        "arraste_cor": NAVY_DEEP,
    },
    "creme": {
        "nome": "Creme",
        "fundo_cor": CREAM,
        "padrao_cor_rgb": (225, 119, 31),
        "padrao_alpha_externo": 25,
        "padrao_alpha_interno": 18,
        "destaque": ORANGE,
        "texto_principal": NAVY_DEEP,
        "texto_secundario": NAVY_MEDIUM,
        "linha": ORANGE,
        "caixa_destaque_fundo": NAVY_DEEP,
        "caixa_destaque_texto": CREAM,
        "logo_cor": ORANGE,
        "handle_cor": NAVY_MEDIUM,
        "arraste_cor": ORANGE,
    },
}


def obter_esquema(nome="azul"):
    """Retorna o dicionário do esquema de cor pedido. Padrão: azul."""
    return ESQUEMAS.get(nome, ESQUEMAS["azul"])


def fundo_esquema(largura, altura, nome_esquema="azul"):
    """
    Cria fundo com padrão de arcos baseado no esquema escolhido.
    Substitui as funções fundo_azul/fundo_laranja antigas.
    """
    esq = obter_esquema(nome_esquema)
    img = Image.new("RGB", (largura, altura), esq["fundo_cor"])
    overlay = ImageDraw.Draw(img, "RGBA")
    espacamento = 160 if altura > 1500 else 140
    raio = 80 if altura > 1500 else 70
    raio_interno = 40 if altura > 1500 else 35
    cor_rgb = esq["padrao_cor_rgb"]
    alpha_ext = esq["padrao_alpha_externo"]
    alpha_int = esq["padrao_alpha_interno"]

    for linha in range(0, altura // espacamento + 2):
        for col in range(0, largura // espacamento + 2):
            cx = col * espacamento + (linha % 2) * espacamento // 2
            cy = linha * espacamento
            bbox = [cx - raio, cy - raio, cx + raio, cy + raio]
            overlay.arc(bbox, start=0, end=360,
                        fill=(*cor_rgb, alpha_ext), width=2)
            bbox2 = [cx - raio_interno, cy - raio_interno,
                     cx + raio_interno, cy + raio_interno]
            overlay.arc(bbox2, start=0, end=360,
                        fill=(*cor_rgb, alpha_int), width=2)
    return img


# ========================================================================
# FUNDOS DA MARCA
# ========================================================================

def fundo_azul(largura, altura):
    """
    Fundo azul-marinho com padrão de arcos sutis em laranja transparente.
    Usado em 90% dos cards da CACD IA.
    """
    img = Image.new("RGB", (largura, altura), NAVY_DEEP)
    overlay = ImageDraw.Draw(img, "RGBA")
    espacamento = 160 if altura > 1500 else 140
    raio = 80 if altura > 1500 else 70
    raio_interno = 40 if altura > 1500 else 35
    for linha in range(0, altura // espacamento + 2):
        for col in range(0, largura // espacamento + 2):
            cx = col * espacamento + (linha % 2) * espacamento // 2
            cy = linha * espacamento
            bbox = [cx - raio, cy - raio, cx + raio, cy + raio]
            overlay.arc(bbox, start=0, end=360, fill=(225, 119, 31, 10), width=2)
            bbox2 = [cx - raio_interno, cy - raio_interno,
                     cx + raio_interno, cy + raio_interno]
            overlay.arc(bbox2, start=0, end=360, fill=(225, 119, 31, 8), width=2)
    return img


def fundo_laranja(largura, altura):
    """
    Fundo laranja com padrão de arcos em laranja escuro.
    Usado em CTAs e quebras de ritmo.
    """
    img = Image.new("RGB", (largura, altura), ORANGE)
    draw = ImageDraw.Draw(img, "RGBA")
    espacamento = 160 if altura > 1500 else 140
    raio = 80 if altura > 1500 else 70
    raio_interno = 40 if altura > 1500 else 35
    for linha in range(0, altura // espacamento + 2):
        for col in range(0, largura // espacamento + 2):
            cx = col * espacamento + (linha % 2) * espacamento // 2
            cy = linha * espacamento
            bbox = [cx - raio, cy - raio, cx + raio, cy + raio]
            draw.arc(bbox, start=0, end=360, fill=(184, 93, 20, 70), width=3)
            bbox2 = [cx - raio_interno, cy - raio_interno,
                     cx + raio_interno, cy + raio_interno]
            draw.arc(bbox2, start=0, end=360, fill=(184, 93, 20, 60), width=2)
    return img


# ========================================================================
# ELEMENTOS DA MARCA
# ========================================================================

def desenhar_logo(draw, x=60, y=60, tamanho=44, cor=ORANGE):
    """Desenha 'CACD IA' como logo."""
    fonte = ImageFont.truetype(FONT_BOLD, tamanho)
    draw.text((x, y), "CACD IA", font=fonte, fill=cor)


def desenhar_handle(draw, formato, cor=CREAM_SOFT):
    """Desenha @cacd.ia no rodapé. Posição se ajusta ao formato."""
    largura, altura = formato
    if altura > 1500:  # story
        y = altura - 70
    else:  # feed
        y = altura - 65
    fonte = ImageFont.truetype(FONT_BOLD, 28 if altura > 1500 else 22)
    draw.text((60, y), "@cacd.ia", font=fonte, fill=cor)


def desenhar_arraste(draw, formato, cor=ORANGE):
    """Desenha 'ARRASTE >>' no canto inferior direito (apenas para feed)."""
    largura, altura = formato
    fonte = ImageFont.truetype(FONT_BOLD, 22)
    texto = "ARRASTE"
    largura_texto, _ = medir(draw, texto, fonte)
    y = altura - 65
    x_texto = largura - 60 - largura_texto - 40
    draw.text((x_texto, y), texto, font=fonte, fill=cor)
    seta_x = largura - 60 - 30
    seta_y = y + 10
    triangulo1 = [(seta_x, seta_y), (seta_x, seta_y + 14),
                  (seta_x + 14, seta_y + 7)]
    triangulo2 = [(seta_x + 16, seta_y), (seta_x + 16, seta_y + 14),
                  (seta_x + 30, seta_y + 7)]
    draw.polygon(triangulo1, fill=cor)
    draw.polygon(triangulo2, fill=cor)


def desenhar_separador(draw, x=60, y=0, comprimento=200, cor=ORANGE, espessura=4):
    """Desenha uma linha separadora horizontal (linha decorativa da marca)."""
    draw.line([(x, y), (x + comprimento, y)], fill=cor, width=espessura)


# ========================================================================
# DEBUG / TESTE
# ========================================================================

if __name__ == "__main__":
    # Teste rápido para verificar se as fontes carregam
    print("=" * 60)
    print("CACD IA — Verificação do módulo de identidade")
    print("=" * 60)

    print(f"\nPasta do kit: {PASTA_KIT}")
    print(f"Pasta de fontes: {PASTA_FONTES}")

    print("\nFontes encontradas:")
    for nome, caminho in [("Bold", FONT_BOLD), ("Medium", FONT_MEDIUM),
                           ("Regular", FONT_REGULAR)]:
        existe = "✓" if os.path.exists(caminho) else "✗ NÃO ENCONTRADA"
        print(f"  [{existe}] {nome}: {caminho}")

    print("\nPaleta:")
    print(f"  Navy: RGB{NAVY_DEEP}")
    print(f"  Orange: RGB{ORANGE}")
    print(f"  Cream: RGB{CREAM}")

    print("\nSe todas as fontes apareceram com [✓], o kit está pronto.")
