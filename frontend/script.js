const campoCep = document.getElementById("cep");
const botaoBuscar = document.getElementById("btnBuscar");
const mensagem = document.getElementById("mensagem");

const resultadoCep = document.getElementById("resultadoCep");
const logradouro = document.getElementById("logradouro");
const bairro = document.getElementById("bairro");
const cidade = document.getElementById("cidade");
const uf = document.getElementById("uf");

const listaHistorico = document.getElementById("listaHistorico");
const botaoLimparHistorico = document.getElementById("btnLimparHistorico");

const API_URL = "http://127.0.0.1:8000";


function formatarCep(cep) {
    const numeros = cep.replace(/\D/g, "");

    if (numeros.length !== 8) {
        return cep;
    }

    return `${numeros.slice(0, 5)}-${numeros.slice(5)}`;
}


function preencherEndereco(endereco) {
    if (!endereco) {
        resultadoCep.textContent = "—";
        logradouro.textContent = "—";
        bairro.textContent = "—";
        cidade.textContent = "—";
        uf.textContent = "—";
        return;
    }

    resultadoCep.textContent = formatarCep(endereco.cep);
    logradouro.textContent = endereco.rua || "Não informado";
    bairro.textContent = endereco.bairro || "Não informado";
    cidade.textContent = endereco.cidade || "Não informado";
    uf.textContent = endereco.uf || "Não informado";
}


async function buscarCep() {
    const cep = campoCep.value.replace(/\D/g, "");

    if (cep.length !== 8) {
        mensagem.textContent = "Digite um CEP válido com 8 números.";
        return;
    }

    mensagem.textContent = "Buscando endereço...";

    try {
        const resposta = await fetch(`${API_URL}/cep/${cep}`);

        if (!resposta.ok) {
            mensagem.textContent =
                resposta.status === 404
                    ? "CEP não encontrado."
                    : "Erro ao consultar o CEP.";
            return;
        }

        const dados = await resposta.json();

        preencherEndereco(dados);

        mensagem.textContent = "Endereço encontrado com sucesso!";

        await carregarHistorico();

    } catch (erro) {
        mensagem.textContent = "Não foi possível conectar à API.";
        console.error(erro);
    }
}


async function carregarHistorico() {
    try {
        const resposta = await fetch(`${API_URL}/historico`);

        if (!resposta.ok) {
            throw new Error("Erro ao carregar histórico");
        }

        const enderecos = await resposta.json();

        if (enderecos.length === 0) {
            listaHistorico.innerHTML = `
                <p class="historico-vazio">
                    Nenhuma consulta realizada ainda.
                </p>
            `;

            botaoLimparHistorico.disabled = true;
            preencherEndereco(null);
            return;
        }

        botaoLimparHistorico.disabled = false;
        listaHistorico.innerHTML = "";

        preencherEndereco(enderecos[0]);

        enderecos.forEach((endereco) => {
            const item = document.createElement("div");
            item.classList.add("item-historico");

            item.innerHTML = `
                <div class="item-info">
                    <strong>${formatarCep(endereco.cep)}</strong>

                    <p>
                        ${endereco.rua || "Rua não informada"}
                        ${endereco.bairro ? ` — ${endereco.bairro}` : ""}
                    </p>
                </div>

                <div class="item-acoes">
                    <span>
                        ${endereco.cidade || "Cidade não informada"}
                        ${endereco.uf ? `/${endereco.uf}` : ""}
                    </span>

                    <button
                        type="button"
                        class="btn-excluir-item"
                        data-cep="${endereco.cep}"
                        title="Excluir esta consulta"
                    >
                        🗑️
                    </button>
                </div>
            `;

            listaHistorico.appendChild(item);
        });

        document
            .querySelectorAll(".btn-excluir-item")
            .forEach((botao) => {
                botao.addEventListener("click", function () {
                    excluirCepIndividual(this.dataset.cep);
                });
            });

    } catch (erro) {
        listaHistorico.innerHTML = `
            <p class="historico-vazio">
                Não foi possível carregar o histórico.
            </p>
        `;

        console.error(erro);
    }
}


async function excluirCepIndividual(cep) {
    const confirmar = window.confirm(
        `Tem certeza que deseja excluir o CEP ${formatarCep(cep)} do histórico?`
    );

    if (!confirmar) {
        return;
    }

    try {
        const resposta = await fetch(
            `${API_URL}/historico/${cep}`,
            {
                method: "DELETE"
            }
        );

        if (!resposta.ok) {
            throw new Error("Erro ao excluir CEP");
        }

        await carregarHistorico();

        mensagem.textContent =
            `CEP ${formatarCep(cep)} removido do histórico.`;

    } catch (erro) {
        mensagem.textContent =
            "Não foi possível excluir este CEP.";

        console.error(erro);
    }
}


async function limparHistorico() {
    const confirmar = window.confirm(
        "Tem certeza que deseja apagar todo o histórico de consultas?"
    );

    if (!confirmar) {
        return;
    }

    try {
        botaoLimparHistorico.disabled = true;
        botaoLimparHistorico.textContent = "Limpando...";

        const resposta = await fetch(
            `${API_URL}/historico`,
            {
                method: "DELETE"
            }
        );

        if (!resposta.ok) {
            throw new Error("Erro ao limpar histórico");
        }

        const dados = await resposta.json();

        await carregarHistorico();

        mensagem.textContent =
            `${dados.registros_removidos} registro(s) removido(s) do histórico.`;

    } catch (erro) {
        mensagem.textContent =
            "Não foi possível limpar o histórico.";

        console.error(erro);

    } finally {
        botaoLimparHistorico.textContent =
            "🗑️ Limpar histórico";
    }
}


botaoBuscar.addEventListener("click", buscarCep);

campoCep.addEventListener("keydown", function (evento) {
    if (evento.key === "Enter") {
        buscarCep();
    }
});

botaoLimparHistorico.addEventListener(
    "click",
    limparHistorico
);


carregarHistorico();