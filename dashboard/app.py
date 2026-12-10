
import html

import altair as alt
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Observatório de Combustíveis",
    page_icon="⛽",
    layout="wide",
)

CAMINHO_DADOS = "data/processed/combustiveis_tratados.csv"

VERDE = "#0F2E24"
AREIA = "#F3EBD9"
AREIA_ESCURA = "#EADFC6"
GRAFITE = "#23272A"
LARANJA = "#E8671B"
LARANJA_TEXTO = "#A8420A"
LINHA = "#CFC4AB"

SIGLAS = ["GNV", "GLP"]

MINIMO_COLETAS_CIDADE = 10

NOMES = {
    "AC": "Acre", "AL": "Alagoas", "AP": "Amapá", "AM": "Amazonas", "BA": "Bahia",
    "CE": "Ceará", "DF": "Distrito Federal", "ES": "Espírito Santo", "GO": "Goiás",
    "MA": "Maranhão", "MT": "Mato Grosso", "MS": "Mato Grosso do Sul",
    "MG": "Minas Gerais", "PA": "Pará", "PB": "Paraíba", "PR": "Paraná",
    "PE": "Pernambuco", "PI": "Piauí", "RJ": "Rio de Janeiro",
    "RN": "Rio Grande do Norte", "RS": "Rio Grande do Sul", "RO": "Rondônia",
    "RR": "Roraima", "SC": "Santa Catarina", "SP": "São Paulo", "SE": "Sergipe",
    "TO": "Tocantins",
}

REGIOES = {
    "N": "Norte",
    "NE": "Nordeste",
    "CO": "Centro-Oeste",
    "SE": "Sudeste",
    "S": "Sul",
}

ESTILO = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,600;12..96,800&family=DM+Sans:wght@400;500;600&family=DM+Mono:wght@400;500&display=swap');

html, body, [class*="css"], .stApp {{
    font-family: 'DM Sans', system-ui, sans-serif;
    color: {GRAFITE};
}}

.stApp {{
    background-color: {AREIA};
}}

[data-testid="stHeader"] {{
    display: none;
}}

[data-testid="stSidebar"] {{
    display: none;
}}

.block-container {{
    padding-top: 0;
    padding-bottom: 3rem;
    max-width: 1280px;
}}

.topo {{
    background: {VERDE};
    width: 100vw;
    margin-left: calc(50% - 50vw);
    padding: 18px max(1rem, calc(50vw - 560px));
    box-sizing: border-box;
    margin-top: -1rem;
    display: flex;
    flex-wrap: wrap;
    gap: 8px 32px;
    align-items: center;
    justify-content: space-between;
}}
.topo-marca {{
    display: flex;
    align-items: center;
    gap: 12px;
    font-family: 'Bricolage Grotesque', sans-serif;
    font-weight: 800;
    font-size: 22px;
    letter-spacing: -0.02em;
    color: {AREIA};
}}
.topo-marca i {{
    width: 14px;
    height: 14px;
    border-radius: 50%;
    background: #F28A3D;
    display: inline-block;
}}
.topo-meta {{
    font-family: 'DM Mono', monospace;
    font-size: 12px;
    letter-spacing: 0.06em;
    color: #B9C7BC;
    text-transform: uppercase;
}}

.rotulo {{
    font-family: 'DM Mono', monospace;
    font-size: 12px;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #4A4E47;
    margin: 0 0 6px 0;
}}
.rotulo b {{
    color: {LARANJA_TEXTO};
    font-weight: 500;
}}

h1, h2, h3 {{
    font-family: 'Bricolage Grotesque', sans-serif;
    color: {GRAFITE};
    letter-spacing: -0.02em;
}}

[data-testid="stButtonGroup"] button[data-variant="pills"] {{
    font-family: 'DM Sans', sans-serif;
    font-weight: 500;
    border: 1.5px solid {GRAFITE};
    border-radius: 10px;
    background: transparent;
    color: {GRAFITE};
    min-height: 44px;
    min-width: 44px;
}}
[data-testid="stButtonGroup"] button[data-variant="pills"] * {{
    color: inherit;
}}
[data-testid="stButtonGroup"] button[data-variant="pills"]:hover {{
    border-color: {VERDE};
    background: {AREIA_ESCURA};
}}
[data-testid="stButtonGroup"] button[data-variant="pills"][aria-checked="true"],
[data-testid="stButtonGroup"] button[data-variant="pills"][aria-pressed="true"],
[data-testid="stButtonGroup"] button[data-variant="pills"][data-selected="true"] {{
    background: {VERDE};
    border-color: {VERDE};
    color: {AREIA};
}}

.stButton button {{
    border: 1.5px solid #9C927B;
    border-radius: 10px;
    background: transparent;
    color: {GRAFITE};
    min-height: 44px;
    font-weight: 500;
}}
.stButton button:hover {{
    border-color: {VERDE};
    color: {VERDE};
}}

[data-testid="stDateInput"] input {{
    background: transparent;
    border-radius: 10px;
}}

hr {{
    border-color: {LINHA};
}}
</style>
"""

st.markdown(ESTILO, unsafe_allow_html=True)


@st.cache_data(ttl=3600)
def carregar_dados():
    dados = pd.read_csv(CAMINHO_DADOS)
    dados["Data da Coleta"] = pd.to_datetime(dados["Data da Coleta"])
    dados["Municipio"] = (
        dados["Municipio"].fillna("Não informado").astype(str).str.strip()
    )
    dados["Bairro"] = (
        dados["Bairro"].fillna("Não informado").astype(str).str.strip()
    )
    dados["Municipio"] = dados["Municipio"].replace("", "Não informado")
    dados["Bairro"] = dados["Bairro"].replace("", "Não informado")
    return dados


def nome_combustivel(produto):
    if produto in SIGLAS:
        return produto
    return produto.title()


def brl(valor):
    return f"{valor:.2f}".replace(".", ",")


def sinal(valor):
    return ("+" if valor >= 0 else "−") + brl(abs(valor))


def inteiro(valor):
    return f"{valor:,}".replace(",", ".")


def cor_delta(delta):
    if delta > 0.004:
        return LARANJA_TEXTO
    if delta < -0.004:
        return VERDE
    return "#4A4E47"


def html_ranking(serie, media, unidade_curta):
    n = len(serie)
    k = min(3, n // 2)
    minimo, maximo = serie.min(), serie.max()
    amplitude = maximo - minimo
    base = minimo - max(0.25 * amplitude, 0.05)
    topo = maximo + max(0.10 * amplitude, 0.02)

    linhas = [
        '<div class="rk cab"><span>UF</span><span>Preço médio</span>'
        f'<span style="text-align:right">{unidade_curta}</span>'
        '<span style="text-align:right">vs média</span></div>'
    ]

    for i, (uf, valor) in enumerate(serie.items()):
        largura = (valor - base) / (topo - base) * 100

        if i < k:
            cor = VERDE
        elif i >= n - k:
            cor = LARANJA
        else:
            cor = "#A9B5A8"

        delta = valor - media

        linhas.append(
            f'<div class="rk"><span class="uf" title="{NOMES.get(uf, uf)}">{uf}</span>'
            f'<div class="barra"><div style="width:{largura:.1f}%;background:{cor}"></div></div>'
            f'<span class="preco">{brl(valor)}</span>'
            f'<span class="delta" style="color:{cor_delta(delta)}">{sinal(delta)}</span></div>'
        )

    return "".join(linhas)


def html_cidades(serie):
    linhas = []

    for (uf, municipio), valor in serie.items():
        linhas.append(
            f'<div class="linha"><span class="n">{html.escape(str(municipio).title())} '
            f'<span class="mini">{uf}</span></span><span class="v">{brl(valor)}</span></div>'
        )

    return "".join(linhas)


ESTILO_SECOES = """
<style>
.cab-fuel {
    display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 14px; margin: 8px 0 12px 0;
}
.cab-fuel h1 {
    margin: 0; padding: 0; font-size: clamp(26px, 3vw, 34px); font-weight: 800;
}
.sec-titulo {
    font-family: 'Bricolage Grotesque', sans-serif; font-weight: 800; font-size: 24px;
    letter-spacing: -0.02em; margin: 0 0 8px 0; color: #23272A;
}
.stats {
    display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    border-top: 3px solid #0F2E24; border-bottom: 1px solid #CFC4AB;
}
.stat { padding: 20px 24px; border-right: 1px solid #CFC4AB; }
.stat:first-child { padding-left: 0; }
.stat:last-child { border-right: 0; }
.stat .valor {
    font-family: 'Bricolage Grotesque', sans-serif; font-weight: 800;
    font-size: clamp(40px, 4.6vw, 60px); letter-spacing: -0.04em; line-height: 1; margin-top: 10px;
}
.stat .legenda { font-size: 15px; margin-top: 8px; color: #4A4E47; }
.stat .legenda b { color: #23272A; }
.verde { color: #0F2E24 !important; }
.laranja { color: #A8420A !important; }
.mini { font-family: 'DM Mono', monospace; font-size: 12px; color: #4A4E47; }
.legenda-cores { display: flex; gap: 16px; font-size: 13px; color: #4A4E47; margin-bottom: 8px; }
.legenda-cores i { display: inline-block; width: 10px; height: 10px; margin-right: 6px; }
.rk {
    display: grid; grid-template-columns: 34px minmax(0, 1fr) 64px 84px; gap: 12px;
    align-items: center; min-height: 34px; border-bottom: 1px solid #DDD2B8;
}
.rk.cab {
    border-bottom: 2px solid #23272A; font-family: 'DM Mono', monospace; font-size: 12px;
    letter-spacing: 0.1em; text-transform: uppercase; color: #4A4E47; min-height: 28px;
}
.rk .uf { font-family: 'DM Mono', monospace; font-size: 13px; font-weight: 500; }
.rk .barra { height: 16px; background: rgba(35, 39, 42, 0.06); }
.rk .barra div { height: 100%; }
.rk .preco { font-family: 'DM Mono', monospace; font-size: 14px; font-weight: 500; text-align: right; }
.rk .delta { font-family: 'DM Mono', monospace; font-size: 12px; text-align: right; }
.lista { border-top: 2px solid #23272A; }
.lista.verde-topo { border-top-color: #0F2E24; }
.lista.laranja-topo { border-top-color: #A8420A; }
.linha {
    display: flex; justify-content: space-between; align-items: baseline; gap: 16px;
    padding: 10px 0; border-bottom: 1px solid #DDD2B8;
}
.linha .n { font-size: 16px; }
.linha .v { font-family: 'DM Mono', monospace; font-size: 15px; font-weight: 500; }
.linha .v .delta { font-size: 12px; margin-right: 14px; font-weight: 400; }
.nota {
    font-family: 'DM Mono', monospace; font-size: 11px; text-transform: uppercase;
    color: #4A4E47; margin-top: 12px; letter-spacing: 0.02em;
}
</style>
"""

st.markdown(ESTILO_SECOES, unsafe_allow_html=True)


df = carregar_dados()

produtos = sorted(df["Produto"].unique())
estados = sorted(df["Estado - Sigla"].unique())

data_minima = df["Data da Coleta"].min().date()
data_maxima = df["Data da Coleta"].max().date()

st.markdown(
    f"""
    <div class="topo">
        <div class="topo-marca"><i></i>Observatório de Combustíveis</div>
        <div class="topo-meta">
            Dados ANP · {data_minima:%d/%m/%Y} a {data_maxima:%d/%m/%Y}
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.write("")

if "estados_selecionados" not in st.session_state:
    st.session_state["estados_selecionados"] = list(estados)


def marcar_todos():
    st.session_state["estados_selecionados"] = list(estados)


def limpar_estados():
    st.session_state["estados_selecionados"] = []


st.markdown('<p class="rotulo">Combustível</p>', unsafe_allow_html=True)

padrao = "GASOLINA" if "GASOLINA" in produtos else produtos[0]

produto_selecionado = st.pills(
    "Combustível",
    produtos,
    selection_mode="single",
    default=padrao,
    format_func=nome_combustivel,
    label_visibility="collapsed",
)

quantidade_estados = len(st.session_state["estados_selecionados"])

st.markdown(
    f'<p class="rotulo" style="margin-top:14px">Estados '
    f"<b>{quantidade_estados}/{len(estados)}</b></p>",
    unsafe_allow_html=True,
)

estados_selecionados = st.pills(
    "Estados",
    estados,
    selection_mode="multi",
    key="estados_selecionados",
    label_visibility="collapsed",
)

estados_selecionados = estados_selecionados or []

col_a, col_b, _ = st.columns([1, 1, 6])
col_a.button("Marcar todos", on_click=marcar_todos, width="stretch")
col_b.button("Limpar", on_click=limpar_estados, width="stretch")

base_localizacao = df[
    df["Estado - Sigla"].isin(estados_selecionados)
]

municipios = sorted(base_localizacao["Municipio"].unique())
opcoes_municipios = ["Todos"] + municipios

if st.session_state.get("municipio_selecionado") not in opcoes_municipios:
    st.session_state["municipio_selecionado"] = "Todos"

st.markdown(
    '<p class="rotulo" style="margin-top:14px">Localização</p>',
    unsafe_allow_html=True,
)

col_municipio, col_bairro = st.columns(2)

municipio_selecionado = col_municipio.selectbox(
    "Município",
    options=opcoes_municipios,
    key="municipio_selecionado",
)

base_bairros = base_localizacao

if municipio_selecionado != "Todos":
    base_bairros = base_bairros[
        base_bairros["Municipio"] == municipio_selecionado
    ]

bairros = sorted(base_bairros["Bairro"].unique())
opcoes_bairros = ["Todos"] + bairros

if st.session_state.get("bairro_selecionado") not in opcoes_bairros:
    st.session_state["bairro_selecionado"] = "Todos"

bairro_selecionado = col_bairro.selectbox(
    "Bairro",
    options=opcoes_bairros,
    key="bairro_selecionado",
)

st.markdown('<p class="rotulo" style="margin-top:14px">Período</p>', unsafe_allow_html=True)

periodo = st.date_input(
    "Período da coleta",
    value=(data_minima, data_maxima),
    min_value=data_minima,
    max_value=data_maxima,
    format="DD/MM/YYYY",
    label_visibility="collapsed",
)

st.divider()

if produto_selecionado is None:
    st.info("Escolha um combustível para ver os resultados.")
    st.stop()

if not estados_selecionados:
    st.info("Marque ao menos um estado para ver os resultados.")
    st.stop()

if not isinstance(periodo, tuple) or len(periodo) != 2:
    st.info("Selecione a data inicial e a final do período.")
    st.stop()

inicio, fim = periodo

mascara = (
    (df["Produto"] == produto_selecionado)
    & (df["Estado - Sigla"].isin(estados_selecionados))
    & (df["Data da Coleta"].dt.date >= inicio)
    & (df["Data da Coleta"].dt.date <= fim)
)

if municipio_selecionado != "Todos":
    mascara &= df["Municipio"] == municipio_selecionado

if bairro_selecionado != "Todos":
    mascara &= df["Bairro"] == bairro_selecionado

dados_filtrados = df[mascara]

if dados_filtrados.empty:
    st.warning("Nenhum registro encontrado para os filtros selecionados.")
    st.stop()

unidade = dados_filtrados["Unidade de Medida"].iloc[0]
unidade_curta = "R$/m³" if "m³" in unidade else "R$/L"

preco_medio = dados_filtrados["Valor de Venda"].mean()

por_estado = (
    dados_filtrados.groupby("Estado - Sigla")["Valor de Venda"].mean().sort_values()
)

uf_barato = por_estado.index[0]
uf_caro = por_estado.index[-1]
menor_preco = por_estado.iloc[0]
maior_preco = por_estado.iloc[-1]
diferenca = maior_preco - menor_preco
diferenca_pct = diferenca / menor_preco * 100

qtd_estados = dados_filtrados["Estado - Sigla"].nunique()
palavra_estados = "estado" if qtd_estados == 1 else "estados"

st.markdown(
    f'<div class="cab-fuel"><h1>{nome_combustivel(produto_selecionado)}</h1>'
    f'<span class="rotulo" style="margin:0">{unidade} · {qtd_estados} {palavra_estados} · '
    f"{inteiro(len(dados_filtrados))} registros</span></div>",
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="stats">'
    '<div class="stat"><div class="rotulo verde">▼ Mais barato</div>'
    f'<div class="valor verde">{brl(menor_preco)}</div>'
    f'<div class="legenda"><b>{NOMES.get(uf_barato, uf_barato)}</b> <span class="mini">{uf_barato}</span></div></div>'
    '<div class="stat"><div class="rotulo">● Média</div>'
    f'<div class="valor">{brl(preco_medio)}</div>'
    '<div class="legenda">de todas as coletas filtradas</div></div>'
    '<div class="stat"><div class="rotulo laranja">▲ Mais caro</div>'
    f'<div class="valor laranja">{brl(maior_preco)}</div>'
    f'<div class="legenda"><b>{NOMES.get(uf_caro, uf_caro)}</b> <span class="mini">{uf_caro}</span></div></div>'
    '<div class="stat"><div class="rotulo">↔ Diferença</div>'
    f'<div class="valor">{brl(diferenca)}</div>'
    f'<div class="legenda">+{brl(diferenca_pct)}% entre o mais barato e o mais caro</div></div>'
    "</div>",
    unsafe_allow_html=True,
)

st.write("")

col_ranking, col_lateral = st.columns([3, 2], gap="large")

with col_ranking:
    st.markdown(
        '<div class="sec-titulo">Ranking de estados</div>'
        '<div class="legenda-cores"><span><i style="background:#0F2E24"></i>3 mais baratos</span>'
        '<span><i style="background:#E8671B"></i>3 mais caros</span></div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        html_ranking(por_estado, preco_medio, unidade_curta),
        unsafe_allow_html=True,
    )

with col_lateral:
    st.markdown('<div class="sec-titulo">Regiões</div>', unsafe_allow_html=True)

    por_regiao = (
        dados_filtrados.groupby("Regiao - Sigla")["Valor de Venda"].mean().sort_values()
    )

    linhas_regiao = []

    for sigla, valor in por_regiao.items():
        delta = valor - preco_medio
        linhas_regiao.append(
            f'<div class="linha"><span class="n">{REGIOES.get(sigla, sigla)}</span>'
            f'<span class="v"><span class="delta" style="color:{cor_delta(delta)}">{sinal(delta)}</span>'
            f"{brl(valor)}</span></div>"
        )

    st.markdown(
        '<div class="lista">' + "".join(linhas_regiao) + "</div>",
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="sec-titulo" style="margin-top:32px">Cidades</div>',
        unsafe_allow_html=True,
    )

    por_cidade = dados_filtrados.groupby(["Estado - Sigla", "Municipio"])[
        "Valor de Venda"
    ].agg(["count", "mean"])

    por_cidade = por_cidade[
        por_cidade["count"] >= MINIMO_COLETAS_CIDADE
    ]["mean"].sort_values()

    if por_cidade.empty:
        st.caption(
            f"Nenhuma cidade com {MINIMO_COLETAS_CIDADE} ou mais coletas nos filtros atuais."
        )
    else:
        st.markdown(
            '<div class="rotulo verde" style="margin-top:8px">▼ 5 mais baratas</div>',
            unsafe_allow_html=True,
        )

        st.markdown(
            '<div class="lista verde-topo">' + html_cidades(por_cidade.head(5)) + "</div>",
            unsafe_allow_html=True,
        )

        st.markdown(
            '<div class="rotulo laranja" style="margin-top:20px">▲ 5 mais caras</div>',
            unsafe_allow_html=True,
        )

        st.markdown(
            '<div class="lista laranja-topo">'
            + html_cidades(por_cidade.tail(5).sort_values(ascending=False))
            + "</div>",
            unsafe_allow_html=True,
        )

        st.markdown(
            f'<div class="nota">Cidades com {MINIMO_COLETAS_CIDADE}+ coletas nos filtros atuais.</div>',
            unsafe_allow_html=True,
        )

st.divider()

st.markdown(
    '<div class="cab-fuel"><div class="sec-titulo" style="margin:0">Evolução no período</div>'
    f'<span class="rotulo" style="margin:0">Preço médio por data de coleta · {unidade_curta} · '
    "localização e período selecionados</span></div>",
    unsafe_allow_html=True,
)

evolucao = dados_filtrados.copy()
evolucao["Data"] = evolucao["Data da Coleta"].dt.normalize()
evolucao = evolucao.groupby("Data", as_index=False)["Valor de Venda"].mean()

linha = (
    alt.Chart(evolucao)
    .mark_line(
        color=LARANJA_TEXTO,
        strokeWidth=3,
        strokeJoin="round",
        strokeCap="round",
    )
    .encode(
        x=alt.X(
            "Data:T",
            title=None,
            axis=alt.Axis(format="%d/%m", grid=False),
        ),
        y=alt.Y(
            "Valor de Venda:Q",
            title=unidade_curta,
            scale=alt.Scale(zero=False),
        ),
        tooltip=[
            alt.Tooltip("Data:T", title="Data", format="%d/%m/%Y"),
            alt.Tooltip(
                "Valor de Venda:Q",
                title=unidade_curta,
                format=".2f",
            ),
        ],
    )
)

grafico = (
    linha
    .properties(
        height=340,
        padding={"left": 5, "right": 20, "top": 10, "bottom": 5},
    )
    .configure_view(stroke=None)
    .configure_axis(
        labelFont="DM Sans",
        titleFont="DM Sans",
        labelColor="#4A4E47",
        titleColor="#4A4E47",
        gridColor="#D9CDB1",
        domainColor="#9C927B",
        tickColor="#9C927B",
    )
)

st.altair_chart(grafico, width="stretch", theme=None)

st.divider()

limite_tabela = 5000

colunas_tabela = [
    "Data da Coleta",
    "Estado - Sigla",
    "Municipio",
    "Bairro",
    "Produto",
    "Bandeira",
    "Revenda",
    "Valor de Venda",
]

tabela = dados_filtrados.sort_values(
    "Data da Coleta",
    ascending=False,
)[colunas_tabela]

st.markdown(
    '<div class="cab-fuel"><div class="sec-titulo" style="margin:0">Dados detalhados</div>'
    f'<span class="rotulo" style="margin:0">{inteiro(len(tabela))} registros'
    + (
        f" · mostrando os {inteiro(limite_tabela)} mais recentes"
        if len(tabela) > limite_tabela
        else ""
    )
    + "</span></div>",
    unsafe_allow_html=True,
)

st.dataframe(
    tabela.head(limite_tabela),
    width="stretch",
    hide_index=True,
    column_config={
        "Data da Coleta": st.column_config.DateColumn(
            "Coleta",
            format="DD/MM/YYYY",
        ),
        "Estado - Sigla": st.column_config.TextColumn(
            "UF",
            width="small",
        ),
        "Municipio": st.column_config.TextColumn("Município"),
        "Bairro": st.column_config.TextColumn("Bairro"),
        "Valor de Venda": st.column_config.NumberColumn(
            unidade_curta,
            format="%.2f",
        ),
    },
)
