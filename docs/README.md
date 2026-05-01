# 🎨 Kit de Automação CACD IA

**Crie cards no padrão visual da CACD IA em segundos, sem precisar do Canva.**

Este kit oferece **dois caminhos** para criar cards:

1. **App local** (recomendado): interface gráfica que abre no navegador. Você preenche um formulário, clica em "Gerar" e o card aparece na tela. Sem editar código.

2. **Scripts Python**: para quem prefere mais controle, edita um arquivo `.py` com seu conteúdo e executa.

---

## 📦 O que tem neste kit

```
cacd_ia_kit/
├── 📂 app/                    ← APP LOCAL (interface gráfica)
│   ├── servidor.py            ← Inicia o app (rode este!)
│   ├── templates/
│   │   └── index.html
│   ├── static/
│   │   ├── style.css
│   │   ├── app.js
│   │   └── fonts/
│   └── saida/                 ← Cards gerados pelo app
│
├── 📂 scripts/                ← SCRIPTS PYTHON (uso avançado)
│   ├── cacd_ia_marca.py       ← Identidade visual (não mexer)
│   ├── criar_card.py          ← Script mestre
│   ├── template_carrossel.py  ← Template em branco para carrosséis
│   └── template_stories.py    ← Template em branco para stories
│
├── 📂 fontes/
│   └── Neuversa-*.ttf         ← Fontes oficiais
│
├── 📂 exemplos/               ← Cards de exemplo (1 de cada tipo)
│
└── 📂 docs/
    ├── README.md              ← Este arquivo
    └── cronograma_4_semanas.md
```

---

## ⚡ Início rápido — App local (recomendado)

### Passo 1 — Instalar Python

**Windows:** Baixe em [python.org/downloads](https://www.python.org/downloads/) → marque "Add Python to PATH" ao instalar.

**Mac:** Abra o Terminal e digite `python3 --version`. Se aparecer um número, já tem instalado.

### Passo 2 — Instalar Flask e Pillow

Abra o Terminal (Mac) ou Prompt de Comando (Windows) e digite:

```bash
pip install Flask Pillow
```

(no Mac, talvez precise: `pip3 install Flask Pillow`)

### Passo 3 — Abrir o app

No Terminal, navegue até a pasta `app/`:

```bash
cd caminho/para/cacd_ia_kit/app
```

Inicie o servidor:

```bash
python servidor.py
```

Você vai ver uma mensagem assim:

```
============================================================
CACD IA — Servidor local de geração de cards
============================================================

Servidor rodando em: http://localhost:5000
```

### Passo 4 — Usar o app

Abra o navegador (Chrome, Safari, Firefox) e digite na barra de endereço:

```
http://localhost:5000
```

Pronto. A interface vai abrir.

**Como funciona:**
1. Escolha o tipo de card no topo (capa, conteúdo, story, etc.)
2. Preencha os campos do formulário
3. Clique em **Gerar Card**
4. O card aparece à direita
5. Clique em **Baixar PNG** e está pronto para postar

**Para parar o servidor:** volte ao Terminal e aperte `Ctrl + C`.

---

## 🎨 Tipos de card disponíveis no app

### Para feed (1080×1350)
| Tipo | Quando usar |
|---|---|
| **Capa** | Capa de carrossel — gancho do post |
| **Conteúdo** | Cards de meio do carrossel |
| **CTA** | Card final laranja com link na bio |

### Para stories e reels (1080×1920)
| Tipo | Quando usar |
|---|---|
| **Story Pergunta** | Story com pergunta para sticker do Instagram |
| **Story Anúncio** | Anúncio de feature, novidade ou atualização |
| **Story Oferta** | Oferta de teste ou desconto com CTA |

---

## 🔧 Caminho alternativo — Scripts Python

Se você prefere editar arquivos Python diretamente (mais flexível para gerar muitos cards de uma vez), abra os arquivos da pasta `scripts/`:

- **`template_carrossel.py`** — copie e cole para criar carrosséis inteiros de uma vez
- **`template_stories.py`** — copie e cole para criar stories
- **`criar_card.py`** — script mestre com 6 exemplos

Para usar: abra um deles num editor de texto, edite os textos, e rode `python nome_do_arquivo.py`.

---

## 💡 Boas práticas

### 1. Caracteres que NÃO funcionam
A fonte Neuversa não suporta:
- Travessão longo `—` → vira caixinha. Use vírgula, dois pontos `:`, ou parênteses
- Multiplicação `×` → vira caixinha. Use barra `/` (ex: "IA generalista / IA treinada")
- Setas Unicode `→` → viram caixinhas. O sistema desenha automaticamente nos campos certos.

### 2. Texto ideal por campo
- **Título:** até 6-7 palavras
- **Corpo:** até 50 palavras (3-4 linhas)
- **Destaque:** até 8 palavras

### 3. Parágrafos no corpo
Para criar parágrafos, deixe uma linha em branco entre eles. O app entende como `\n\n` e separa visualmente.

### 4. Sempre revise antes de postar
A automação te dá velocidade, mas a curadoria é humana. Confira:
- Texto sem erros de digitação
- Hierarquia narrativa coerente
- Tom alinhado com a marca

---

## 🤔 Erros comuns

### "ModuleNotFoundError: No module named 'flask'"
Volte ao Passo 2 e rode `pip install Flask`.

### "Address already in use" ao iniciar o servidor
Já tem outro app rodando na porta 5000. Pare-o ou edite `servidor.py` na última linha:
```python
app.run(host="127.0.0.1", port=5001, debug=False)  # mudou para 5001
```

### O navegador diz "Não foi possível conectar"
Confirme que o Terminal mostra "Servidor rodando em: http://localhost:5000". Se não, o servidor não está ativo — rode `python servidor.py` de novo.

### Apareceu uma "caixinha" no PNG
A fonte Neuversa não tem aquele caractere. Veja seção "Caracteres que NÃO funcionam".

### Texto saindo cortado no card
Encurte o texto. Os tamanhos das fontes são fixos para garantir consistência visual.

---

## 🚀 Próximos passos sugeridos

1. **Hoje:** Instale Python + Flask + Pillow, rode o servidor, abra no navegador
2. **Esta semana:** Crie seus primeiros cards reais usando o app
3. **Próximas 2 semanas:** Configure o **Meta Business Suite** (gratuito) para programar os posts
4. **Use o cronograma** em `docs/cronograma_4_semanas.md` como guia

---

## 🛡️ Segurança e privacidade

- O servidor roda **apenas no seu computador** (em `localhost:5000`).
- Não fica exposto na internet. Ninguém de fora consegue acessar.
- Nenhum dado seu sai do seu computador.
- Os cards gerados ficam na pasta `app/saida/`. Pode apagar quando quiser.

Boas postagens.
