from abc import ABC, abstractmethod


class Imovel(ABC):
    """Classe base para os tipos de imóvel da imobiliária R.M."""

    VALOR_CONTRATO = 2000.0
    MAX_PARCELAS_CONTRATO = 5

    def __init__(self, quartos: int = 1, possui_garagem: bool = False) -> None:
        self.quartos = quartos
        self.possui_garagem = possui_garagem

    @property
    @abstractmethod
    def tipo(self) -> str:
        """Nome do tipo de imóvel."""

    @abstractmethod
    def calcular_aluguel_base(self) -> float:
        """Calcula o valor mensal sem descontos."""

    def detalhar_composicao(self) -> list[tuple[str, float]]:
        """Retorna a composição do valor mensal (descrição, valor)."""
        return []

    def __str__(self) -> str:
        return self.tipo


class Apartamento(Imovel):
    VALOR_BASE = 700.0
    ADICIONAL_2_QUARTOS = 200.0
    ADICIONAL_GARAGEM = 300.0
    DESCONTO_SEM_CRIANCAS = 0.05

    def __init__(
        self,
        quartos: int = 1,
        possui_garagem: bool = False,
        possui_criancas: bool = True,
    ) -> None:
        if quartos not in (1, 2):
            raise ValueError("Apartamento aceita apenas 1 ou 2 quartos.")
        super().__init__(quartos=quartos, possui_garagem=possui_garagem)
        self.possui_criancas = possui_criancas

    @property
    def tipo(self) -> str:
        return "Apartamento"

    def calcular_aluguel_base(self) -> float:
        total = self.VALOR_BASE
        if self.quartos == 2:
            total += self.ADICIONAL_2_QUARTOS
        if self.possui_garagem:
            total += self.ADICIONAL_GARAGEM
        return total

    def calcular_aluguel_mensal(self) -> float:
        total = self.calcular_aluguel_base()
        if not self.possui_criancas:
            total *= 1 - self.DESCONTO_SEM_CRIANCAS
        return round(total, 2)

    def detalhar_composicao(self) -> list[tuple[str, float]]:
        itens = [("Valor base (1 quarto)", self.VALOR_BASE)]
        if self.quartos == 2:
            itens.append(("Adicional 2º quarto", self.ADICIONAL_2_QUARTOS))
        if self.possui_garagem:
            itens.append(("Vaga de garagem", self.ADICIONAL_GARAGEM))
        if not self.possui_criancas:
            desconto = round(self.calcular_aluguel_base() * self.DESCONTO_SEM_CRIANCAS, 2)
            itens.append(("Desconto 5% (sem crianças)", -desconto))
        return itens


class Casa(Imovel):
    VALOR_BASE = 900.0
    ADICIONAL_2_QUARTOS = 250.0
    ADICIONAL_GARAGEM = 300.0

    def __init__(self, quartos: int = 1, possui_garagem: bool = False) -> None:
        if quartos not in (1, 2):
            raise ValueError("Casa aceita apenas 1 ou 2 quartos.")
        super().__init__(quartos=quartos, possui_garagem=possui_garagem)

    @property
    def tipo(self) -> str:
        return "Casa"

    def calcular_aluguel_base(self) -> float:
        total = self.VALOR_BASE
        if self.quartos == 2:
            total += self.ADICIONAL_2_QUARTOS
        if self.possui_garagem:
            total += self.ADICIONAL_GARAGEM
        return total

    def calcular_aluguel_mensal(self) -> float:
        return round(self.calcular_aluguel_base(), 2)

    def detalhar_composicao(self) -> list[tuple[str, float]]:
        itens = [("Valor base (1 quarto)", self.VALOR_BASE)]
        if self.quartos == 2:
            itens.append(("Adicional 2º quarto", self.ADICIONAL_2_QUARTOS))
        if self.possui_garagem:
            itens.append(("Vaga de garagem", self.ADICIONAL_GARAGEM))
        return itens


class Estudio(Imovel):
    VALOR_BASE = 1200.0
    PACOTE_2_VAGAS = 250.0
    VAGA_EXTRA = 60.0

    def __init__(self, vagas_estacionamento: int = 0) -> None:
        if vagas_estacionamento < 0:
            raise ValueError("Número de vagas não pode ser negativo.")
        super().__init__(quartos=1, possui_garagem=vagas_estacionamento > 0)
        self.vagas_estacionamento = vagas_estacionamento

    @property
    def tipo(self) -> str:
        return "Estúdio"

    def _calcular_estacionamento(self) -> float:
        if self.vagas_estacionamento <= 0:
            return 0.0
        # Pacote inicial: até 2 vagas por R$ 250,00; extras a R$ 60,00 cada
        extras = max(0, self.vagas_estacionamento - 2)
        return self.PACOTE_2_VAGAS + extras * self.VAGA_EXTRA

    def calcular_aluguel_base(self) -> float:
        return self.VALOR_BASE + self._calcular_estacionamento()

    def calcular_aluguel_mensal(self) -> float:
        return round(self.calcular_aluguel_base(), 2)

    def detalhar_composicao(self) -> list[tuple[str, float]]:
        itens = [("Valor base do estúdio", self.VALOR_BASE)]
        if self.vagas_estacionamento > 0:
            itens.append(
                (
                    f"Estacionamento ({self.vagas_estacionamento} vaga(s))",
                    self._calcular_estacionamento(),
                )
            )
        return itens
