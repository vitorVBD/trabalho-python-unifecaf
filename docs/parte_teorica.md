# Parte Teórica – Fluxograma e Estrutura Lógica

**Disciplina:** Algorithmic Thinking & Introduction to Object-Oriented Programming  
**Projeto:** Orçamento de Aluguel – Imobiliária R.M  
**Entrega:** 25% da nota

---

## 1. Objetivo da aplicação

Automatizar a geração de orçamentos de aluguel mensal para casas, apartamentos e estúdios, aplicando regras de preço, adicionais, descontos e parcelamento do contrato imobiliário.

---

## 2. Pensamento algorítmico aplicado

O problema foi decomposto em etapas sequenciais:

1. **Entrada:** coletar dados do cliente e do imóvel desejado.
2. **Processamento:** calcular o aluguel conforme o tipo de imóvel e regras comerciais.
3. **Saída:** exibir o orçamento e, opcionalmente, exportar as 12 parcelas em CSV.

Essa decomposição segue o ciclo clássico **entrada → processamento → saída**, facilitando validação, manutenção e reuso do código.

### Pseudocódigo principal

```
INÍCIO
  ENQUANTO usuário desejar gerar orçamento FAÇA
    ler nome do cliente
    ler se possui crianças

    escolher tipo de imóvel (Apartamento | Casa | Estúdio)

    SE Apartamento OU Casa ENTÃO
      ler quantidade de quartos (1 ou 2)
      ler se deseja garagem
    SENÃO  # Estúdio
      ler quantidade de vagas de estacionamento
    FIM SE

    ler número de parcelas do contrato (1 a 5)

    calcular aluguel mensal
    calcular valor da parcela do contrato

    exibir resumo do orçamento

    SE usuário confirmar ENTÃO
      gerar arquivo CSV com 12 meses
    FIM SE
  FIM ENQUANTO
FIM
```

---

## 3. Fluxograma da aplicação

```mermaid
flowchart TD
    A([Início]) --> B[Cadastrar cliente]
    B --> C{Tipo de imóvel?}

    C -->|Apartamento| D[Ler quartos e garagem]
    C -->|Casa| E[Ler quartos e garagem]
    C -->|Estúdio| F[Ler vagas de estacionamento]

    D --> G[Definir parcelas do contrato 1-5]
    E --> G
    F --> G

    G --> H[Calcular aluguel mensal]
    H --> I{É apartamento sem crianças?}
    I -->|Sim| J[Aplicar desconto de 5%]
    I -->|Não| K[Manter valor calculado]
    J --> L[Exibir orçamento]
    K --> L

    L --> M{Gerar CSV?}
    M -->|Sim| N[Exportar 12 parcelas]
    M -->|Não| O{Novo orçamento?}
    N --> O

    O -->|Sim| B
    O -->|Não| P([Fim])
```

---

## 4. Estrutura orientada a objetos

A solução utiliza **herança**, **encapsulamento** e **polimorfismo**:

| Classe | Responsabilidade |
|--------|------------------|
| `Cliente` | Guarda nome e informação sobre crianças |
| `Imovel` (abstrata) | Define contrato comum e valor do contrato imobiliário |
| `Apartamento` | Regras de preço, garagem e desconto de 5% |
| `Casa` | Regras de preço e garagem |
| `Estudio` | Regras de preço e estacionamento |
| `Orcamento` | Une cliente + imóvel, exibe resumo e gera CSV |

### Diagrama de classes (simplificado)

```mermaid
classDiagram
    class Cliente {
        +nome: str
        +possui_criancas: bool
    }

    class Imovel {
        <<abstract>>
        +VALOR_CONTRATO: float
        +quartos: int
        +possui_garagem: bool
        +calcular_aluguel_base()*
        +detalhar_composicao()
    }

    class Apartamento {
        +possui_criancas: bool
        +calcular_aluguel_mensal()
    }

    class Casa {
        +calcular_aluguel_mensal()
    }

    class Estudio {
        +vagas_estacionamento: int
        +calcular_aluguel_mensal()
    }

    class Orcamento {
        +cliente: Cliente
        +imovel: Imovel
        +parcelas_contrato: int
        +resumo()
        +gerar_csv()
    }

    Imovel <|-- Apartamento
    Imovel <|-- Casa
    Imovel <|-- Estudio
    Orcamento --> Cliente
    Orcamento --> Imovel
```

---

## 5. Regras de negócio implementadas

| Regra | Valor |
|-------|-------|
| Apartamento (1 quarto) | R$ 700,00 |
| Casa (1 quarto) | R$ 900,00 |
| Estúdio | R$ 1.200,00 |
| Apartamento 2 quartos | + R$ 200,00 |
| Casa 2 quartos | + R$ 250,00 |
| Garagem (apto/casa) | + R$ 300,00 |
| Estacionamento estúdio (até 2 vagas) | R$ 250,00 |
| Vaga extra no estúdio | + R$ 60,00 |
| Desconto apto sem crianças | 5% |
| Contrato imobiliário | R$ 2.000,00 (até 5x) |
| Exportação | CSV com 12 parcelas mensais |

---

## 6. Comentários sobre a estrutura do código

- A classe abstrata `Imovel` evita repetição e garante que todo imóvel saiba calcular seu valor.
- Cada subclasse concentra apenas as regras do seu tipo (**responsabilidade única**).
- A classe `Orcamento` não mistura regras de preço: ela apenas orquestra o resultado.
- A geração do CSV separa a **apresentação dos dados** do **cálculo**, facilitando futuras interfaces (HTML, por exemplo).

---

## 7. Conclusão

O projeto demonstra o uso de pensamento algorítmico (decomposição e sequência lógica) e de orientação a objetos (abstração, herança e polimorfismo) para resolver um problema real de negócio de uma imobiliária.
