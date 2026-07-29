# Orçamento de Aluguel – Imobiliária R.M

Aplicação em Python com **Programação Orientada a Objetos** para gerar orçamentos de aluguel mensal de casas, apartamentos e estúdios.

## Funcionalidades

- Interface web moderna (HTML/CSS/JS)
- Cálculo de aluguel para **Apartamento**, **Casa** e **Estúdio**
- Adicionais de quartos e garagem/estacionamento
- Desconto de 5% em apartamentos para clientes sem crianças
- Contrato imobiliário de R$ 2.000,00 parcelável em até 5 vezes
- Exportação de arquivo **CSV** com as 12 parcelas do orçamento
- Interface de console (opcional)

## Estrutura do projeto

```
trabalho-python-unifecaf/
├── app.py                  # Servidor da interface web
├── main.py                 # Interface de console
├── models/
│   ├── cliente.py
│   ├── imovel.py
│   └── orcamento.py
├── static/
│   ├── index.html
│   ├── styles.css
│   └── app.js
├── docs/
│   └── parte_teorica.md
└── README.md
```

## Como executar (interface web)

Requisitos: Python 3.10 ou superior (sem bibliotecas externas).

```bash
python3 app.py
```

Abra no navegador: [http://127.0.0.1:8000](http://127.0.0.1:8000)

## Console (opcional)

```bash
python3 main.py
```

## Exemplo de cálculo

Apartamento com 2 quartos, garagem e cliente sem crianças, contrato em 5x:

- Base: R$ 700,00
- 2º quarto: + R$ 200,00
- Garagem: + R$ 300,00
- Subtotal: R$ 1.200,00
- Desconto 5%: − R$ 60,00
- **Aluguel mensal: R$ 1.140,00**
- Contrato: 5x de R$ 400,00

## Parte teórica

O material com fluxograma, pseudocódigo e diagrama de classes está em [`docs/parte_teorica.md`](docs/parte_teorica.md).

## Vídeo pitch

Grave um vídeo de até 4 minutos demonstrando:

1. Objetivo da aplicação
2. Trechos principais do código (classes e cálculo)
3. Navegação na interface web e geração do CSV

Publique no YouTube ou LinkedIn e envie o link para avaliação.

## Autor

Projeto acadêmico – UniFECAF  
Disciplina: Algorithmic Thinking & Introduction to Object-Oriented Programming
