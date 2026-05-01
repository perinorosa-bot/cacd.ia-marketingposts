"""
========================================================================
CACD IA — Servidor local para geração de cards
========================================================================

Roda um servidor web local que serve uma interface gráfica para
criar cards no padrão visual da CACD IA.

COMO USAR:
1. Instale dependências: pip install Flask Pillow
2. Execute: python servidor.py
3. Abra no navegador: http://localhost:5000

O servidor roda apenas localmente (não fica exposto na internet).
========================================================================
"""

import os
import sys
import io
import uuid
from datetime import datetime
from flask import Flask, render_template, request, send_file, jsonify, send_from_directory

# Importa o módulo de criação de cards
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
from criar_card import criar_card as gerar_card_imagem
import criar_card as cc_module

# Configurar pasta de saída do app (separada da pasta exemplos/)
PASTA_APP = os.path.dirname(os.path.abspath(__file__))
PASTA_SAIDA_APP = os.path.join(PASTA_APP, "saida")
os.makedirs(PASTA_SAIDA_APP, exist_ok=True)

# Sobrescrever a pasta de saída do módulo criar_card para apontar para saida/
cc_module.PASTA_SAIDA = PASTA_SAIDA_APP


# ========================================================================
# APP FLASK
# ========================================================================

app = Flask(
    __name__,
    template_folder=os.path.join(PASTA_APP, "templates"),
    static_folder=os.path.join(PASTA_APP, "static"),
)


@app.route("/")
def index():
    """Página principal — interface de criação de cards."""
    return render_template("index.html")


@app.route("/api/gerar", methods=["POST"])
def gerar_card():
    """
    Endpoint que recebe os dados do formulário e gera o card.
    Retorna URL da imagem gerada.
    """
    try:
        dados = request.get_json()
        tipo = dados.get("tipo")
        esquema = dados.get("esquema", "azul")
        campos = dados.get("campos", {})

        # Limpar valores vazios opcionais
        campos_limpos = {k: v for k, v in campos.items() if v is not None and v != ""}

        # Nome único do arquivo (timestamp + uuid curto)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        identificador = uuid.uuid4().hex[:6]
        nome_arquivo = f"{tipo}_{esquema}_{timestamp}_{identificador}"

        # Gerar o card
        caminho = gerar_card_imagem(tipo, nome_arquivo, esquema=esquema, **campos_limpos)

        nome_png = os.path.basename(caminho)

        return jsonify({
            "ok": True,
            "url": f"/saida/{nome_png}",
            "nome_arquivo": nome_png,
            "download_url": f"/download/{nome_png}",
        })
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({
            "ok": False,
            "erro": str(e),
        }), 400


@app.route("/saida/<nome>")
def servir_imagem(nome):
    """Serve a imagem gerada para visualização inline."""
    return send_from_directory(PASTA_SAIDA_APP, nome)


@app.route("/download/<nome>")
def baixar_imagem(nome):
    """Força download da imagem."""
    return send_from_directory(PASTA_SAIDA_APP, nome, as_attachment=True)


@app.route("/api/historico")
def historico():
    """Retorna lista das últimas imagens geradas, mais recentes primeiro."""
    arquivos = []
    for nome in os.listdir(PASTA_SAIDA_APP):
        if nome.endswith(".png"):
            caminho = os.path.join(PASTA_SAIDA_APP, nome)
            arquivos.append({
                "nome": nome,
                "url": f"/saida/{nome}",
                "download_url": f"/download/{nome}",
                "modificado": os.path.getmtime(caminho),
            })
    arquivos.sort(key=lambda x: x["modificado"], reverse=True)
    return jsonify(arquivos[:30])  # últimos 30


# ========================================================================
# INICIALIZAÇÃO
# ========================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("CACD IA — Servidor local de geração de cards")
    print("=" * 60)
    print()
    print("Servidor rodando em: http://localhost:5000")
    print("Pasta de saída: " + PASTA_SAIDA_APP)
    print()
    print("Para parar o servidor: Ctrl+C")
    print("=" * 60)
    print()

    # Rodar apenas localmente (não expõe na rede)
    app.run(host="127.0.0.1", port=5000, debug=False)
