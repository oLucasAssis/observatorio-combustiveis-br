import pandas as pd

caminho_entrada = "data/raw/ca-2026-01/Preços semestrais - AUTOMOTIVOS_2026_01.csv"
caminho_saida = "data/processed/combustiveis_tratados.csv"

df = pd.read_csv(
    caminho_entrada,
    sep=";",
    decimal=",",
    encoding="utf-8-sig"
)

df["Data da Coleta"] = pd.to_datetime(
    df["Data da Coleta"],
    dayfirst=True,
    errors="coerce"
)

colunas = [
    "Regiao - Sigla",
    "Estado - Sigla",
    "Municipio",
    "Bairro",
    "Revenda",
    "CNPJ da Revenda",
    "Produto",
    "Data da Coleta",
    "Valor de Venda",
    "Unidade de Medida",
    "Bandeira"
]

df = df[colunas].copy()

print("\nVALIDAÇÃO DOS DADOS")
print("Linhas antes da validação:", len(df))
print("Datas inválidas:", df["Data da Coleta"].isna().sum())
print("Preços inválidos:", (df["Valor de Venda"].isna() | (df["Valor de Venda"] <= 0)).sum())
print("Campos essenciais vazios:", df[[
    "Regiao - Sigla",
    "Estado - Sigla",
    "Municipio",
    "Produto"
]].isna().sum().sum())

df = df.dropna(subset=[
    "Regiao - Sigla",
    "Estado - Sigla",
    "Municipio",
    "Produto",
    "Data da Coleta",
    "Valor de Venda"
])

df = df[df["Valor de Venda"] > 0]

df = df.drop_duplicates()

df = df.sort_values(
    ["Data da Coleta", "Estado - Sigla", "Municipio", "Produto"]
)

df.to_csv(
    caminho_saida,
    index=False,
    encoding="utf-8-sig"
)

print("\nBASE PREPARADA")
print("Dimensões:", df.shape)
print("Arquivo salvo em:", caminho_saida)
print("\nAMOSTRA DOS DADOS")
print(df.head().to_string(index=False))