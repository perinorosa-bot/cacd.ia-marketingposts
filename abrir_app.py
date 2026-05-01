"""
========================================================================
ABRIR APP CACD IA — Atalho de inicialização
========================================================================

Este é o jeito mais simples de iniciar o app:
1. Dê duplo clique neste arquivo (Mac/Linux), OU
2. No Terminal: python abrir_app.py

O app vai iniciar e abrir automaticamente no seu navegador.
========================================================================
"""

import os
import sys
import time
import webbrowser
import subprocess
from threading import Timer

# Garante que estamos rodando da pasta certa
PASTA_KIT = os.path.dirname(os.path.abspath(__file__))
PASTA_APP = os.path.join(PASTA_KIT, "app")

if not os.path.exists(PASTA_APP):
    print("ERRO: Não encontrei a pasta 'app/' do kit.")
    print(f"Local esperado: {PASTA_APP}")
    sys.exit(1)


def abrir_navegador():
    """Abre o navegador no app após pequeno delay (servidor já está pronto)."""
    webbrowser.open("http://localhost:5000")


print("=" * 60)
print("CACD IA — Iniciando o app local")
print("=" * 60)
print()
print("Quando o servidor estiver pronto, o navegador abre automático.")
print("Para parar: aperte Ctrl+C neste terminal.")
print()

# Abre o navegador depois de 2 segundos (tempo do servidor inicializar)
Timer(2.0, abrir_navegador).start()

# Roda o servidor
os.chdir(PASTA_APP)
subprocess.run([sys.executable, "servidor.py"])
