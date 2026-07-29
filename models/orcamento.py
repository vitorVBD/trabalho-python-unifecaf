import csv
from datetime import datetime
from pathlib import Path

from .cliente import Cliente
from .imovel import Apartamento, Casa, Estudio, Imovel


class Orcamento:
    """Gera e exibe o orçamento de aluguel mensal."""

    def __init__(
        self,
        cliente: Cliente,
        imovel: Imovel,
        parcelas_contrato: int = 1,
    ) -> None:
        if not 1 <= parcelas_contrato <= Imovel.MAX_PARCELAS_CONTRATO:
            raise ValueError(
                f"O contrato pode ser parcelado em até {Imovel.MAX_PARCELAS_CONTRATO} vezes."
            )
        self.cliente = cliente
        self.imovel = imovel
        self.parcelas_contrato = parcelas_contrato
        self.data_geracao = datetime.now()

    @property
    def aluguel_mensal(self) -> float:
        if isinstance(self.imovel, Apartamento):
            return self.imovel.calcular_aluguel_mensal()
        if isinstance(self.imovel, (Casa, Estudio)):
            return self.imovel.calcular_aluguel_mensal()
        return round(self.imovel.calcular_aluguel_base(), 2)

    @property
    def valor_contrato(self) -> float:
        return Imovel.VALOR_CONTRATO

    @property
    def valor_parcela_contrato(self) -> float:
        return round(self.valor_contrato / self.parcelas_contrato, 2)

    def to_dict(self) -> dict:
        """Retorna o orçamento em formato estruturado (para API/interface)."""
        return {
            "data": self.data_geracao.strftime("%d/%m/%Y %H:%M"),
            "cliente": {
                "nome": self.cliente.nome,
                "possui_criancas": self.cliente.possui_criancas,
            },
            "imovel": {
                "tipo": self.imovel.tipo,
                "quartos": getattr(self.imovel, "quartos", 1),
                "possui_garagem": self.imovel.possui_garagem,
                "vagas_estacionamento": getattr(
                    self.imovel, "vagas_estacionamento", 0
                ),
            },
            "composicao": [
                {"descricao": desc, "valor": valor, "valor_formatado": self._brl(valor)}
                for desc, valor in self.imovel.detalhar_composicao()
            ],
            "aluguel_mensal": self.aluguel_mensal,
            "aluguel_mensal_formatado": self._brl(self.aluguel_mensal),
            "valor_contrato": self.valor_contrato,
            "valor_contrato_formatado": self._brl(self.valor_contrato),
            "parcelas_contrato": self.parcelas_contrato,
            "valor_parcela_contrato": self.valor_parcela_contrato,
            "valor_parcela_contrato_formatado": self._brl(self.valor_parcela_contrato),
            "parcelas": self._parcelas(),
        }

    def resumo(self) -> str:
        dados = self.to_dict()
        linhas = [
            "=" * 50,
            "       R.M IMOBILIÁRIA - ORÇAMENTO DE ALUGUEL",
            "=" * 50,
            f"Data: {dados['data']}",
            f"Cliente: {self.cliente}",
            f"Tipo de imóvel: {dados['imovel']['tipo']}",
            "-" * 50,
            "Composição do aluguel mensal:",
        ]

        for item in dados["composicao"]:
            linhas.append(f"  • {item['descricao']}: R$ {item['valor_formatado']}")

        linhas.extend(
            [
                "-" * 50,
                f"Aluguel mensal orçado: R$ {dados['aluguel_mensal_formatado']}",
                f"Valor do contrato: R$ {dados['valor_contrato_formatado']}",
                (
                    f"Contrato parcelado em {dados['parcelas_contrato']}x "
                    f"de R$ {dados['valor_parcela_contrato_formatado']}"
                ),
                "=" * 50,
            ]
        )
        return "\n".join(linhas)

    def _parcelas(self) -> list[dict]:
        parcelas = []
        for mes in range(1, 13):
            parcela_contrato = (
                self.valor_parcela_contrato if mes <= self.parcelas_contrato else 0.0
            )
            total_mes = round(self.aluguel_mensal + parcela_contrato, 2)
            parcelas.append(
                {
                    "mes": mes,
                    "referencia": f"Mês {mes:02d}",
                    "aluguel_mensal": self.aluguel_mensal,
                    "parcela_contrato": parcela_contrato,
                    "total_mes": total_mes,
                }
            )
        return parcelas

    def gerar_csv_texto(self) -> str:
        """Retorna o conteúdo CSV das 12 parcelas."""
        from io import StringIO

        buffer = StringIO()
        escritor = csv.writer(buffer, delimiter=";")
        escritor.writerow(
            [
                "Parcela",
                "Referencia",
                "Tipo_Imovel",
                "Cliente",
                "Aluguel_Mensal",
                "Parcela_Contrato",
                "Total_Mes",
            ]
        )
        for parcela in self._parcelas():
            escritor.writerow(
                [
                    parcela["mes"],
                    parcela["referencia"],
                    self.imovel.tipo,
                    self.cliente.nome,
                    f"{parcela['aluguel_mensal']:.2f}".replace(".", ","),
                    f"{parcela['parcela_contrato']:.2f}".replace(".", ","),
                    f"{parcela['total_mes']:.2f}".replace(".", ","),
                ]
            )
        return buffer.getvalue()

    def gerar_csv(self, caminho: str | Path | None = None) -> Path:
        """Gera arquivo CSV com as 12 parcelas (meses) do orçamento."""
        if caminho is None:
            pasta = Path("orcamentos")
            pasta.mkdir(exist_ok=True)
            nome = f"orcamento_{self.data_geracao.strftime('%Y%m%d_%H%M%S')}.csv"
            caminho = pasta / nome
        else:
            caminho = Path(caminho)
            caminho.parent.mkdir(parents=True, exist_ok=True)

        caminho.write_text(self.gerar_csv_texto(), encoding="utf-8")
        return caminho

    @staticmethod
    def _brl(valor: float) -> str:
        return f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
