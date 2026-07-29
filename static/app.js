const form = document.getElementById("form-orcamento");
const resultado = document.getElementById("resultado");
const statusEl = document.getElementById("status");
const btnCsv = document.getElementById("btn-csv");
const opcoesResidencia = document.getElementById("opcoes-residencia");
const opcoesEstudio = document.getElementById("opcoes-estudio");

let ultimoPayload = null;

function tipoSelecionado() {
  return form.querySelector('input[name="tipo"]:checked')?.value || "apartamento";
}

function atualizarCamposPorTipo() {
  const tipo = tipoSelecionado();
  const ehEstudio = tipo === "estudio";
  opcoesResidencia.classList.toggle("hidden", ehEstudio);
  opcoesEstudio.classList.toggle("hidden", !ehEstudio);
}

function coletarPayload() {
  const tipo = tipoSelecionado();
  return {
    nome: document.getElementById("nome").value.trim(),
    possui_criancas: document.getElementById("possui_criancas").checked,
    tipo,
    quartos: Number(document.getElementById("quartos").value),
    possui_garagem: document.getElementById("possui_garagem").checked,
    vagas_estacionamento: Number(document.getElementById("vagas").value || 0),
    parcelas_contrato: Number(document.getElementById("parcelas").value),
  };
}

function setStatus(mensagem, erro = false) {
  statusEl.textContent = mensagem;
  statusEl.classList.toggle("is-error", erro);
}

function brl(valor) {
  return Number(valor).toLocaleString("pt-BR", {
    style: "currency",
    currency: "BRL",
  });
}

function renderResultado(dados) {
  resultado.hidden = false;
  resultado.style.animation = "none";
  // reinicia animação
  void resultado.offsetWidth;
  resultado.style.animation = "";

  document.getElementById("resultado-aluguel").textContent =
    `R$ ${dados.aluguel_mensal_formatado}`;
  document.getElementById("resultado-meta").textContent =
    `${dados.imovel.tipo} · ${dados.cliente.nome} · ${dados.data}`;

  const lista = document.getElementById("composicao");
  lista.innerHTML = dados.composicao
    .map(
      (item) => `
      <li class="${item.valor < 0 ? "is-discount" : ""}">
        <span>${item.descricao}</span>
        <span>R$ ${item.valor_formatado}</span>
      </li>`
    )
    .join("");

  document.getElementById("resultado-contrato").innerHTML =
    `<strong>Contrato:</strong> R$ ${dados.valor_contrato_formatado}
     em ${dados.parcelas_contrato}x de R$ ${dados.valor_parcela_contrato_formatado}`;

  const tbody = document.querySelector("#tabela-parcelas tbody");
  tbody.innerHTML = dados.parcelas
    .map(
      (p) => `
      <tr>
        <td>${p.referencia}</td>
        <td>${brl(p.aluguel_mensal)}</td>
        <td>${brl(p.parcela_contrato)}</td>
        <td>${brl(p.total_mes)}</td>
      </tr>`
    )
    .join("");

  btnCsv.disabled = false;
  resultado.scrollIntoView({ behavior: "smooth", block: "nearest" });
}

async function calcular(event) {
  event.preventDefault();
  const payload = coletarPayload();

  if (!payload.nome) {
    setStatus("Informe o nome do cliente.", true);
    document.getElementById("nome").focus();
    return;
  }

  setStatus("Calculando...");
  try {
    const resposta = await fetch("/api/orcamento", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const dados = await resposta.json();
    if (!resposta.ok) {
      throw new Error(dados.erro || "Não foi possível calcular o orçamento.");
    }
    ultimoPayload = payload;
    renderResultado(dados);
    setStatus("Orçamento gerado com sucesso.");
  } catch (erro) {
    btnCsv.disabled = true;
    setStatus(erro.message, true);
  }
}

async function baixarCsv() {
  if (!ultimoPayload) return;
  setStatus("Gerando CSV...");
  try {
    const resposta = await fetch("/api/csv", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(ultimoPayload),
    });
    if (!resposta.ok) {
      const dados = await resposta.json();
      throw new Error(dados.erro || "Falha ao gerar CSV.");
    }
    const blob = await resposta.blob();
    const disposition = resposta.headers.get("Content-Disposition") || "";
    const match = /filename="?([^"]+)"?/.exec(disposition);
    const nome = match?.[1] || "orcamento.csv";
    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");
    link.href = url;
    link.download = nome;
    document.body.appendChild(link);
    link.click();
    link.remove();
    URL.revokeObjectURL(url);
    setStatus(`CSV baixado: ${nome}`);
  } catch (erro) {
    setStatus(erro.message, true);
  }
}

form.querySelectorAll('input[name="tipo"]').forEach((input) => {
  input.addEventListener("change", atualizarCamposPorTipo);
});

form.addEventListener("submit", calcular);
btnCsv.addEventListener("click", baixarCsv);
atualizarCamposPorTipo();
