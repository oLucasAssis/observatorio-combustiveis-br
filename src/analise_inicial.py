import pandas as pd

caminho = "data/raw/ca-2026-01/Preços semestrais - AUTOMOTIVOS_2026_01.csv"

df = pd.read_csv(
    caminho,
    sep=";",
    decimal=",",
    encoding="utf-8-sig"
)

df["Data da Coleta"] = pd.to_datetime(
    df["Data da Coleta"],
    dayfirst=True
)

gasolina = df[df["Produto"] == "GASOLINA"].copy()

print("\nDIMENSÕES DA BASE")
print(df.shape)

print("\nPRODUTOS")
print(df["Produto"].value_counts())

print("\nESTADOS REPRESENTADOS")
print(df["Estado - Sigla"].nunique())

print("\nPERÍODO DAS COLETAS")
print("Início:", df["Data da Coleta"].min())
print("Fim:", df["Data da Coleta"].max())

print("\nVALORES AUSENTES")
print(df.isna().sum())

print("\nDUPLICATAS EXATAS")
print("Quantidade:", df.duplicated().sum())

colunas_verificacao = [
    "CNPJ da Revenda",
    "Produto",
    "Data da Coleta"
]

print("\nPOSSÍVEIS DUPLICATAS")
print("Quantidade:", df.duplicated(subset=colunas_verificacao).sum())

print("\nQUANTIDADE DE POSTOS")
print(df["CNPJ da Revenda"].nunique())

print("\nQUANTIDADE DE MUNICÍPIOS")
print(df["Municipio"].nunique())

analise_precos = df.groupby("Produto")["Valor de Venda"].agg(
    ["count", "mean", "min", "max"]
)

analise_precos.columns = [
    "Quantidade",
    "Preço médio",
    "Menor preço",
    "Maior preço"
]

print("\nESTATÍSTICAS DE PREÇOS POR PRODUTO")
print(analise_precos.round(2).to_string())

precos_estados = gasolina.groupby("Estado - Sigla")["Valor de Venda"].agg(
    ["count", "mean", "min", "max"]
)

precos_estados.columns = [
    "Quantidade",
    "Preço médio",
    "Menor preço",
    "Maior preço"
]

precos_estados = precos_estados.sort_values(
    "Preço médio",
    ascending=False
)

print("\nPREÇO DA GASOLINA POR ESTADO")
print(precos_estados.round(2).to_string())

print("\nCINCO ESTADOS COM GASOLINA MAIS CARA")
print(precos_estados.head(5).round(2).to_string())

print("\nCINCO ESTADOS COM GASOLINA MAIS BARATA")
print(precos_estados.tail(5).sort_values("Preço médio").round(2).to_string())

precos_regioes = gasolina.groupby("Regiao - Sigla")["Valor de Venda"].agg(
    ["count", "mean", "min", "max"]
)

precos_regioes.columns = [
    "Quantidade",
    "Preço médio",
    "Menor preço",
    "Maior preço"
]

precos_regioes = precos_regioes.sort_values(
    "Preço médio",
    ascending=False
)

print("\nPREÇO DA GASOLINA POR REGIÃO")
print(precos_regioes.round(2).to_string())

media_por_registro = gasolina["Valor de Venda"].mean()

media_por_posto = gasolina.groupby(
    "CNPJ da Revenda"
)["Valor de Venda"].mean().mean()

print("\nCOMPARAÇÃO DAS MÉDIAS DA GASOLINA")
print(f"Média por registro: R$ {media_por_registro:.2f}")
print(f"Média por posto: R$ {media_por_posto:.2f}")
print(f"Diferença: R$ {abs(media_por_registro - media_por_posto):.2f}")

gasolina["Mes"] = gasolina["Data da Coleta"].dt.to_period("M")

evolucao_mensal = gasolina.groupby("Mes")["Valor de Venda"].agg(
    ["count", "mean", "min", "max"]
)

evolucao_mensal.columns = [
    "Quantidade",
    "Preço médio",
    "Menor preço",
    "Maior preço"
]

print("\nEVOLUÇÃO MENSAL DA GASOLINA")
print(evolucao_mensal.round(2).to_string())

preco_municipio = gasolina.groupby(
    ["Estado - Sigla", "Municipio"]
)["Valor de Venda"].agg(
    ["count", "mean", "min", "max"]
)

preco_municipio.columns = [
    "Quantidade",
    "Preço médio",
    "Menor preço",
    "Maior preço"
]

preco_municipio = preco_municipio[
    preco_municipio["Quantidade"] >= 10
]

print("\nCINCO MUNICÍPIOS COM GASOLINA MAIS CARA")
print(preco_municipio.sort_values(
    "Preço médio", ascending=False
).head(5).round(2).to_string())

print("\nCINCO MUNICÍPIOS COM GASOLINA MAIS BARATA")
print(preco_municipio.sort_values(
    "Preço médio", ascending=True
).head(5).round(2).to_string())

precos_regiao = df.groupby(
    ["Regiao - Sigla", "Produto"]
)["Valor de Venda"].agg(
    ["count", "mean"]
)

precos_regiao.columns = [
    "Quantidade",
    "Preço médio"
]

print("\nPREÇO MÉDIO DOS COMBUSTÍVEIS POR REGIÃO")
print(precos_regiao.round(2).to_string())
