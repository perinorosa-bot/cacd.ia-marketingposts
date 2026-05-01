/* ========================================================================
   CACD IA — Lógica da interface de geração de cards
   ======================================================================== */

// ========================================================================
// DEFINIÇÃO DOS CAMPOS POR TIPO DE CARD
// ========================================================================

const CAMPOS_POR_TIPO = {
    abertura: {
        nome: "Capa de carrossel",
        descricao: "Card de abertura para um carrossel no feed. Formato 1080×1350.",
        campos: [
            {
                nome: "selo",
                rotulo: "Selo (etiqueta no topo)",
                ajuda: "Texto curto em maiúsculas, ex: COMPARATIVO, MÉTODO DE ESTUDO",
                tipo: "input",
                placeholder: "MÉTODO DE ESTUDO",
                obrigatorio: true,
            },
            {
                nome: "titulo_creme",
                rotulo: "Título — parte 1 (cor creme)",
                ajuda: "Primeira parte do título. Aparece em cor creme.",
                tipo: "input",
                placeholder: "Como estudar",
                obrigatorio: true,
            },
            {
                nome: "titulo_laranja",
                rotulo: "Título — parte 2 (cor laranja)",
                ajuda: "Segunda parte do título, em destaque laranja.",
                tipo: "input",
                placeholder: "para o CACD.",
                obrigatorio: true,
            },
            {
                nome: "subtitulo",
                rotulo: "Subtítulo",
                ajuda: "Frase descritiva curta abaixo do título.",
                tipo: "textarea",
                placeholder: "3 princípios que fazem diferença na preparação.",
                obrigatorio: true,
            },
        ],
    },

    conteudo: {
        nome: "Card de conteúdo",
        descricao: "Card de meio do carrossel, com título, texto e destaque opcional.",
        campos: [
            {
                nome: "numerador",
                rotulo: "Numerador",
                ajuda: "Ex: '01' ou '01 / 04' (mostra qual posição no carrossel).",
                tipo: "input",
                placeholder: "01 / 03",
                obrigatorio: true,
            },
            {
                nome: "titulo",
                rotulo: "Título",
                ajuda: "Título principal do card. Até 6-7 palavras funciona melhor.",
                tipo: "input",
                placeholder: "O cérebro aprende quando recupera, não quando lê.",
                obrigatorio: true,
            },
            {
                nome: "corpo",
                rotulo: "Corpo do texto",
                ajuda: "Texto principal. Use linha em branco para separar parágrafos.",
                tipo: "textarea",
                placeholder: "Primeiro parágrafo aqui.\n\nSegundo parágrafo, separado por linha em branco.",
                obrigatorio: true,
            },
            {
                nome: "destaque",
                rotulo: "Destaque",
                ajuda: "Frase em caixa laranja na base. Deixe vazio se não quiser.",
                tipo: "input",
                placeholder: "Quem só lê, esquece. Quem resolve, fixa.",
                obrigatorio: false,
            },
        ],
    },

    cta: {
        nome: "Card de CTA",
        descricao: "Card final do carrossel com fundo laranja e chamada à ação.",
        campos: [
            {
                nome: "titulo",
                rotulo: "Título",
                ajuda: "Frase principal de chamada à ação. Curta e impactante.",
                tipo: "input",
                placeholder: "Treine como se fosse a prova.",
                obrigatorio: true,
            },
            {
                nome: "subtitulo",
                rotulo: "Subtítulo",
                ajuda: "Texto explicando a oferta ou benefício.",
                tipo: "textarea",
                placeholder: "Questões ilimitadas no padrão da banca, geradas em tempo real.",
                obrigatorio: true,
            },
            {
                nome: "cta",
                rotulo: "Texto do CTA",
                ajuda: "Frase de ação na base do card. Padrão: 'Link na bio'.",
                tipo: "input",
                placeholder: "Link na bio",
                valor_padrao: "Link na bio",
                obrigatorio: false,
            },
        ],
    },

    story_pergunta: {
        nome: "Story de pergunta",
        descricao: "Story limpo com pergunta no terço superior. Espaço livre para sticker.",
        campos: [
            {
                nome: "pergunta",
                rotulo: "Pergunta",
                ajuda: "Pergunta que aparecerá em laranja, grande, na metade superior.",
                tipo: "textarea",
                placeholder: "O que falta nas plataformas que você já usou para estudar para o CACD?",
                obrigatorio: true,
            },
        ],
    },

    story_anuncio: {
        nome: "Story de anúncio",
        descricao: "Para anunciar feature nova, atualização, evento.",
        campos: [
            {
                nome: "selo",
                rotulo: "Selo",
                ajuda: "Etiqueta no topo. Ex: ATUALIZAÇÕES, NOVIDADE.",
                tipo: "input",
                placeholder: "ATUALIZAÇÕES",
                obrigatorio: true,
            },
            {
                nome: "titulo_creme",
                rotulo: "Título — parte 1 (cor creme)",
                ajuda: "Primeira parte do título.",
                tipo: "input",
                placeholder: "A plataforma evolui",
                obrigatorio: true,
            },
            {
                nome: "titulo_laranja",
                rotulo: "Título — parte 2 (cor laranja)",
                ajuda: "Segunda parte do título, em destaque.",
                tipo: "input",
                placeholder: "com vocês.",
                obrigatorio: true,
            },
            {
                nome: "corpo",
                rotulo: "Texto explicativo",
                ajuda: "Texto explicando o anúncio.",
                tipo: "textarea",
                placeholder: "Cada feedback que vocês mandam vira ajuste, melhoria ou nova funcionalidade.",
                obrigatorio: true,
            },
        ],
    },

    story_oferta: {
        nome: "Story de oferta",
        descricao: "Oferta de teste gratuito ou desconto, com call to action.",
        campos: [
            {
                nome: "pergunta",
                rotulo: "Pergunta convidativa",
                ajuda: "Pergunta em laranja que abre o story.",
                tipo: "input",
                placeholder: "Ainda não conhece a plataforma e quer testar?",
                obrigatorio: true,
            },
            {
                nome: "instrucao",
                rotulo: "Instrução",
                ajuda: "O que a pessoa precisa fazer. Aparece em creme grande.",
                tipo: "textarea",
                placeholder: "Responde esse story com seu e-mail e liberamos 7 dias do plano Diplomata.",
                obrigatorio: true,
            },
            {
                nome: "nota",
                rotulo: "Nota",
                ajuda: "Nota pequena opcional. Deixe vazio se não quiser.",
                tipo: "input",
                placeholder: "Acesso liberado no mesmo dia.",
                obrigatorio: false,
            },
        ],
    },
};


// ========================================================================
// ESTADO E ELEMENTOS
// ========================================================================

let tipoSelecionado = "abertura";
let esquemaSelecionado = "azul";
let valoresFormulario = {};

const tiposGrid = document.getElementById("tipos-grid");
const esquemasGrid = document.getElementById("esquemas-grid");
const camposFormulario = document.getElementById("campos-formulario");
const formulario = document.getElementById("formulario");
const btnGerar = document.getElementById("btn-gerar");
const btnLimpar = document.getElementById("btn-limpar");
const previewArea = document.getElementById("preview-area");
const erroArea = document.getElementById("erro-area");
const historicoGrid = document.getElementById("historico-grid");
const toast = document.getElementById("toast");


// ========================================================================
// RENDERIZAÇÃO DOS CAMPOS
// ========================================================================

function renderizarCampos() {
    const config = CAMPOS_POR_TIPO[tipoSelecionado];
    valoresFormulario = {}; // limpa valores ao trocar tipo

    let html = '';

    config.campos.forEach((campo) => {
        const obrigatorioMarca = campo.obrigatorio ? '' : '<span class="opcional">(opcional)</span>';
        const valorPadrao = campo.valor_padrao || '';

        html += `<div class="form-grupo">`;
        html += `<label for="campo-${campo.nome}">${campo.rotulo}${obrigatorioMarca}</label>`;
        html += `<span class="ajuda">${campo.ajuda}</span>`;

        if (campo.tipo === "textarea") {
            html += `<textarea id="campo-${campo.nome}" name="${campo.nome}"
                     placeholder="${escapeHtml(campo.placeholder)}"
                     ${campo.obrigatorio ? 'required' : ''}>${valorPadrao}</textarea>`;
        } else {
            html += `<input type="text" id="campo-${campo.nome}" name="${campo.nome}"
                     placeholder="${escapeHtml(campo.placeholder)}"
                     value="${valorPadrao}"
                     ${campo.obrigatorio ? 'required' : ''}>`;
        }

        html += `</div>`;
    });

    camposFormulario.innerHTML = html;
}


function escapeHtml(texto) {
    const div = document.createElement("div");
    div.textContent = texto;
    return div.innerHTML.replace(/"/g, '&quot;');
}


// ========================================================================
// SELEÇÃO DE TIPO
// ========================================================================

tiposGrid.addEventListener("click", (e) => {
    const card = e.target.closest(".tipo-card");
    if (!card) return;

    document.querySelectorAll(".tipo-card").forEach(c => c.classList.remove("ativo"));
    card.classList.add("ativo");
    tipoSelecionado = card.dataset.tipo;
    renderizarCampos();
    erroArea.innerHTML = '';
});


// ========================================================================
// SELEÇÃO DE ESQUEMA DE COR
// ========================================================================

esquemasGrid.addEventListener("click", (e) => {
    const card = e.target.closest(".esquema-card");
    if (!card) return;

    document.querySelectorAll(".esquema-card").forEach(c => c.classList.remove("ativo"));
    card.classList.add("ativo");
    esquemaSelecionado = card.dataset.esquema;
});


// ========================================================================
// GERAÇÃO DO CARD
// ========================================================================

formulario.addEventListener("submit", async (e) => {
    e.preventDefault();
    erroArea.innerHTML = '';

    // Coletar valores do formulário
    const campos = {};
    const config = CAMPOS_POR_TIPO[tipoSelecionado];

    config.campos.forEach((campo) => {
        const elemento = document.getElementById(`campo-${campo.nome}`);
        const valor = elemento.value.trim();
        if (valor || campo.obrigatorio) {
            campos[campo.nome] = valor;
        }
    });

    // Mostrar loading no preview
    previewArea.innerHTML = `
        <div class="loading">
            <div class="spinner"></div>
            <p>Gerando seu card...</p>
        </div>
    `;
    btnGerar.disabled = true;

    try {
        const resposta = await fetch("/api/gerar", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                tipo: tipoSelecionado,
                esquema: esquemaSelecionado,
                campos: campos,
            }),
        });

        const dados = await resposta.json();

        if (!dados.ok) {
            throw new Error(dados.erro || "Erro ao gerar card.");
        }

        mostrarPreview(dados);
        carregarHistorico();
        mostrarToast("Card gerado com sucesso!");

    } catch (erro) {
        previewArea.innerHTML = `
            <div class="preview-vazio">
                <p>Algo deu errado.</p>
                <p class="dica">Tente novamente.</p>
            </div>
        `;
        erroArea.innerHTML = `<div class="erro">${erro.message}</div>`;
    } finally {
        btnGerar.disabled = false;
    }
});


function mostrarPreview(dados) {
    previewArea.innerHTML = `
        <div class="preview-imagem-container">
            <img src="${dados.url}?t=${Date.now()}" alt="Preview do card">
            <div class="preview-acoes">
                <a href="${dados.download_url}" class="btn btn-primario" download>
                    Baixar PNG
                </a>
                <button type="button" class="btn btn-secundario" id="btn-novo">
                    Gerar outro
                </button>
            </div>
        </div>
    `;

    document.getElementById("btn-novo").addEventListener("click", () => {
        formulario.reset();
        previewArea.innerHTML = `
            <div class="preview-vazio">
                <div class="preview-vazio-icone">+</div>
                <p>Preencha o formulário ao lado</p>
                <p class="dica">e o card aparece aqui.</p>
            </div>
        `;
    });
}


// ========================================================================
// LIMPAR FORMULÁRIO
// ========================================================================

btnLimpar.addEventListener("click", () => {
    formulario.reset();
    erroArea.innerHTML = '';
});


// ========================================================================
// HISTÓRICO
// ========================================================================

async function carregarHistorico() {
    try {
        const resposta = await fetch("/api/historico");
        const arquivos = await resposta.json();

        if (!arquivos || arquivos.length === 0) {
            historicoGrid.innerHTML = '<div class="historico-vazio">Nenhum card gerado ainda nesta sessão.</div>';
            return;
        }

        let html = '';
        arquivos.forEach((arquivo) => {
            html += `
                <div class="historico-item" data-url="${arquivo.url}">
                    <img src="${arquivo.url}" alt="${arquivo.nome}">
                </div>
            `;
        });
        historicoGrid.innerHTML = html;

        // Click no histórico recarrega o preview
        historicoGrid.querySelectorAll(".historico-item").forEach((item) => {
            item.addEventListener("click", () => {
                const url = item.dataset.url;
                const nome = url.split("/").pop();
                previewArea.innerHTML = `
                    <div class="preview-imagem-container">
                        <img src="${url}" alt="Card do histórico">
                        <div class="preview-acoes">
                            <a href="/download/${nome}" class="btn btn-primario" download>
                                Baixar PNG
                            </a>
                        </div>
                    </div>
                `;
            });
        });

    } catch (erro) {
        console.error("Erro ao carregar histórico:", erro);
    }
}


// ========================================================================
// TOAST DE SUCESSO
// ========================================================================

function mostrarToast(mensagem) {
    toast.textContent = mensagem;
    toast.classList.add("mostrar");
    setTimeout(() => toast.classList.remove("mostrar"), 2500);
}


// ========================================================================
// INICIALIZAÇÃO
// ========================================================================

renderizarCampos();
carregarHistorico();
