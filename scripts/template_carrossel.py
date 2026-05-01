"""
========================================================================
TEMPLATE EM BRANCO — Crie um carrossel novo em 5 minutos
========================================================================

INSTRUÇÕES:
1. Copie este arquivo e renomeie (ex: meu_carrossel_questao_semana.py)
2. Edite os textos abaixo com seu conteúdo
3. Execute: python meu_carrossel_questao_semana.py
4. Os cards vão aparecer na pasta exemplos/

Cada bloco "criar_card(...)" cria um card. Adicione, remova ou
duplique blocos conforme precisar.
========================================================================
"""

import os
import sys

# Importa o script mestre
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from criar_card import criar_card


# ========================================================================
# SEUS CARDS — EDITE OS TEXTOS ABAIXO
# ========================================================================

# ─── CARD 1: CAPA ───
criar_card(
    tipo="abertura",
    nome_arquivo="meu_carrossel_01_capa",
    selo="MUDE AQUI",                                    # Ex: "COMPARATIVO", "MÉTODO"
    titulo_creme="Primeira parte do título",             # Cor creme
    titulo_laranja="segunda parte do título.",           # Cor laranja
    subtitulo="Subtítulo descritivo do conteúdo do carrossel.",
)


# ─── CARD 2: CONTEÚDO ───
criar_card(
    tipo="conteudo",
    nome_arquivo="meu_carrossel_02_ponto1",
    numerador="01 / 03",                                  # Pode ser "01" ou "01 / 03"
    titulo="Seu título aqui em até duas linhas.",
    corpo=(
        "Primeiro parágrafo do conteúdo.\n\n"
        "Segundo parágrafo, separado por linha em branco."
    ),
    # destaque="Frase de destaque opcional",            # Descomente para adicionar
)


# ─── CARD 3: CONTEÚDO ───
criar_card(
    tipo="conteudo",
    nome_arquivo="meu_carrossel_03_ponto2",
    numerador="02 / 03",
    titulo="Outro título aqui.",
    corpo="Texto explicativo do segundo ponto.",
    destaque="Esta frase aparece em caixa laranja na base.",
)


# ─── CARD 4: CTA FINAL ───
criar_card(
    tipo="cta",
    nome_arquivo="meu_carrossel_04_cta",
    titulo="Frase de chamada à ação.",
    subtitulo="Subtítulo explicando a oferta ou benefício.",
    cta="Link na bio",                                    # Pode mudar para "Saiba mais" etc
)


# ========================================================================
# Mensagem de finalização
# ========================================================================

print("\n✓ Carrossel criado! Veja os arquivos PNG na pasta exemplos/")
print("   Os cards estão numerados na ordem certa para postar.")
