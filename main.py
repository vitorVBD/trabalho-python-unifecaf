#!/usr/bin/env python3
"""
R.M Imobiliária - Orçamento de Aluguel
Aplicação de console com Programação Orientada a Objetos.
"""

from models import Apartamento, Casa, Cliente, Estudio, Orcamento


def limpar_tela() -> None:
    print("\n" * 2)


def ler_opcao(mensagem: str, opcoes: set[str]) -> str:
    while True:
        escolha = input(mensagem).strip()
        if escolha in opcoes:
            return escolha
        print(f"Opção inválida. Digite uma das opções: {', '.join(sorted(opcoes))}")


def ler_sim_nao(mensagem: str) -> bool:
    return ler_opcao(mensagem, {"s", "n", "S", "N"}).lower() == "s"


def ler_inteiro(mensagem: str, minimo: int, maximo: int) -> int:
    while True:
        try:
            valor = int(input(mensagem).strip())
            if minimo <= valor <= maximo:
                return valor
            print(f"Digite um número entre {minimo} e {maximo}.")
        except ValueError:
            print("Valor inválido. Digite um número inteiro.")


def cadastrar_cliente() -> Cliente:
    print("\n--- Dados do Cliente ---")
    nome = input("Nome do cliente: ").strip()
    possui_criancas = ler_sim_nao("Possui crianças? (s/n): ")
    return Cliente(nome=nome, possui_criancas=possui_criancas)


def escolher_imovel(cliente: Cliente):
    print("\n--- Tipo de Locação ---")
    print("1) Apartamento  - R$ 700,00 / 1 quarto")
    print("2) Casa         - R$ 900,00 / 1 quarto")
    print("3) Estúdio      - R$ 1.200,00")

    tipo = ler_opcao("Escolha o tipo (1-3): ", {"1", "2", "3"})

    if tipo == "1":
        quartos = ler_inteiro("Número de quartos (1 ou 2): ", 1, 2)
        garagem = ler_sim_nao("Incluir vaga de garagem (+R$ 300,00)? (s/n): ")
        return Apartamento(
            quartos=quartos,
            possui_garagem=garagem,
            possui_criancas=cliente.possui_criancas,
        )

    if tipo == "2":
        quartos = ler_inteiro("Número de quartos (1 ou 2): ", 1, 2)
        garagem = ler_sim_nao("Incluir vaga de garagem (+R$ 300,00)? (s/n): ")
        return Casa(quartos=quartos, possui_garagem=garagem)

    print("\nEstacionamento do estúdio:")
    print("  • Pacote de até 2 vagas: R$ 250,00")
    print("  • Cada vaga adicional: R$ 60,00")
    vagas = ler_inteiro("Quantidade de vagas (0 para nenhuma): ", 0, 20)
    return Estudio(vagas_estacionamento=vagas)


def escolher_parcelas_contrato() -> int:
    print("\n--- Contrato Imobiliário ---")
    print(f"Valor do contrato: R$ 2.000,00")
    print("Pode ser parcelado em até 5 vezes.")
    return ler_inteiro("Em quantas vezes deseja parcelar o contrato (1 a 5)? ", 1, 5)


def main() -> None:
    print("=" * 50)
    print("   R.M IMOBILIÁRIA - ORÇAMENTO DE ALUGUEL")
    print("=" * 50)
    print("Sistema para geração de orçamentos de locação")
    print("de casas, apartamentos e estúdios.")

    while True:
        cliente = cadastrar_cliente()
        imovel = escolher_imovel(cliente)
        parcelas = escolher_parcelas_contrato()

        orcamento = Orcamento(
            cliente=cliente,
            imovel=imovel,
            parcelas_contrato=parcelas,
        )

        limpar_tela()
        print(orcamento.resumo())

        if ler_sim_nao("\nDeseja gerar o arquivo CSV com as 12 parcelas? (s/n): "):
            caminho = orcamento.gerar_csv()
            print(f"Arquivo gerado com sucesso: {caminho.resolve()}")

        if not ler_sim_nao("\nGerar outro orçamento? (s/n): "):
            print("\nObrigado por utilizar o sistema da R.M Imobiliária!")
            break


if __name__ == "__main__":
    main()
