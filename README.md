# Observatório de Preços de Combustíveis no Brasil

Projeto de análise de dados desenvolvido com Python, Pandas e Streamlit, utilizando dados públicos da Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP).

## Objetivo

Analisar os preços de combustíveis no Brasil, identificando diferenças entre estados e regiões, médias de preços, variações entre municípios e evolução dos valores ao longo do período analisado.

## Tecnologias

- Python
- Pandas
- Streamlit
- Altair
- Git e GitHub

## Fonte dos dados

Os dados são provenientes da série histórica de preços de combustíveis da ANP.

[Consultar dados abertos da ANP](https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/serie-historica-de-precos-de-combustiveis)

## Funcionalidades

- Seleção de combustível.
- Filtros por estado e período.
- Indicadores de preços médios e diferenças entre estados.
- Ranking de preços médios estaduais.
- Comparação entre regiões.
- Identificação dos municípios com maiores e menores médias.
- Gráfico de evolução dos preços.
- Tabela detalhada das coletas.

## Estrutura do projeto

```text
observatorio-combustiveis-br/
├── dashboard/
│   └── app.py
├── data/
│   ├── raw/
│   └── processed/
├── src/
│   ├── analise_inicial.py
│   └── preparar_dados.py
├── .streamlit/
│   └── config.toml
├── .gitignore
├── README.md
└── requirements.txt
```

## Como executar

Clone o repositório:

```bash
git clone https://github.com/oLucasAssis/observatorio-combustiveis-br.git
cd observatorio-combustiveis-br
```

Crie e ative o ambiente virtual:

```bash
py -m venv .venv
```

No Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute o dashboard:

```bash
streamlit run dashboard/app.py
```

## Status

Em desenvolvimento.