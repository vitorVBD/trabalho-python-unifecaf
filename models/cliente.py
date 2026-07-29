class Cliente:
    """Representa o cliente interessado na locação."""

    def __init__(self, nome: str, possui_criancas: bool = False) -> None:
        self.nome = nome.strip() or "Cliente"
        self.possui_criancas = possui_criancas

    def __str__(self) -> str:
        status = "possui crianças" if self.possui_criancas else "não possui crianças"
        return f"{self.nome} ({status})"
