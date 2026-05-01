"""
========================================================================
TEMPLATE EM BRANCO — Crie stories rapidamente
========================================================================

INSTRUÇÕES:
1. Copie este arquivo e renomeie (ex: meus_stories_segunda.py)
2. Edite os textos abaixo
3. Execute: python meus_stories_segunda.py
4. Os stories aparecem na pasta exemplos/

Stories são verticais (1080x1920) — formato do Instagram Stories e Reels.
========================================================================
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from criar_card import criar_card


# ========================================================================
# OPÇÃO 1: STORY DE PERGUNTA
# ========================================================================
# Story limpo, com uma pergunta grande no terço superior.
# Toda a metade inferior fica livre para colar o sticker do Instagram.

criar_card(
    tipo="story_pergunta",
    nome_arquivo="meu_story_01_pergunta",
    pergunta="Sua pergunta aqui — pode ser longa ou curta.",
)


# ========================================================================
# OPÇÃO 2: STORY DE ANÚNCIO
# ========================================================================
# Para anunciar feature nova, atualização, evento, etc.

criar_card(
    tipo="story_anuncio",
    nome_arquivo="meu_story_02_anuncio",
    selo="ATUALIZAÇÕES",                       # Ex: "NOVIDADE", "AVISO"
    titulo_creme="Primeira parte",             # Creme
    titulo_laranja="do título.",               # Laranja
    corpo=(
        "Texto explicativo do anúncio.\n\n"
        "Pode ter mais de um parágrafo."
    ),
)


# ========================================================================
# OPÇÃO 3: STORY DE OFERTA
# ========================================================================
# Para ofertas de teste gratuito, descontos, condições especiais.

criar_card(
    tipo="story_oferta",
    nome_arquivo="meu_story_03_oferta",
    pergunta="Pergunta convidativa aqui?",     # Em laranja
    instrucao=(
        "Instrução clara do que a pessoa "
        "deve fazer para aproveitar a oferta."
    ),
    nota="Nota pequena opcional embaixo.",     # Pode omitir
)


print("\n✓ Stories criados! Veja os arquivos PNG na pasta exemplos/")
print("   Adicione os stickers (caixa de pergunta, link, etc.) no Instagram.")
