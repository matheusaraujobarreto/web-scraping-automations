from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException
import pandas as pd
import numpy as np
import io

options = Options()
options.add_experimental_option("detach", True)

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
pd.set_option('display.max_colwidth', None)

def esperar_elemento(driver, seletor, tipo=By.XPATH, tempo=10, acao="clicar"):
    wait = WebDriverWait(driver, tempo)
    try:
        if acao == "clicar":
            elemento = wait.until(EC.element_to_be_clickable((tipo, seletor)))
            elemento.click()
        elif acao == "visivel":
            return wait.until(EC.visibility_of_element_located((tipo, seletor)))
        elif acao == "presente":
            return wait.until(EC.presence_of_element_located((tipo, seletor)))
        return True
    except TimeoutException:
        return False
    except ElementClickInterceptedException:
        elemento = driver.find_element(tipo, seletor)
        driver.execute_script("arguments[0].click();", elemento)
        return True

def pegar_autor(tr):
    th = tr.find_elements(By.TAG_NAME, "th")
    return th[0].text.strip() if th else None


def extrair_coluna_emenda(tr):
    el = tr.find_elements(By.CSS_SELECTOR, 'td[data-th="Emenda"]')
    return el[0].text.strip() if el else None


def extrair_coluna_titulo_subtitulo(tr):
    el = tr.find_elements(By.CSS_SELECTOR, 'td[data-th="Título/Subtítulo"]')
    return el[0].text.strip() if el else None


def extrair_coluna_gnd(tr):
    el = tr.find_elements(By.CSS_SELECTOR, 'td[data-th="GND"]')
    return el[0].text.strip() if el else None


def extrair_coluna_ma(tr):
    el = tr.find_elements(By.CSS_SELECTOR, 'td[data-th="MA"]')
    return el[0].text.strip() if el else None


def extrair_coluna_rp(tr):
    el = tr.find_elements(By.CSS_SELECTOR, 'td[data-th="RP"]')
    return el[0].text.strip() if el else None


def extrair_coluna_fonte(tr):
    el = tr.find_elements(By.CSS_SELECTOR, 'td[data-th="Fonte"]')
    return el[0].text.strip() if el else None


def extrair_coluna_valor(tr):
    el = tr.find_elements(By.CSS_SELECTOR, 'td[data-th="Valor"]')
    return el[0].text.strip() if el else None


def extrair_df_tabela_completa(driver, xpath_da_tabela):

    tabela = esperar_elemento(driver, xpath_da_tabela, acao="visivel")

    dados = []
    autor_atual = None

    for tr in tabela.find_elements(By.CSS_SELECTOR, "tbody tr"):

        nome = pegar_autor(tr)
        if nome:
            autor_atual = nome
            continue

        linha = {
            "Autor": autor_atual,
            "Emenda": extrair_coluna_emenda(tr),
            "Título/Subtítulo": extrair_coluna_titulo_subtitulo(tr),
            "GND": extrair_coluna_gnd(tr),
            "MA": extrair_coluna_ma(tr),
            "RP": extrair_coluna_rp(tr),
            "Valor": extrair_coluna_valor(tr)
        }

        if any(linha.values()):
            dados.append(linha)

    return pd.DataFrame(dados)


# Parâmetros da consulta
CODIGO_ORGAO = "00000"
ANO = "2026"
TOTAL_PAGINAS = 22

driver.get(
    f"https://www.camara.leg.br/orcamento-da-uniao/loa/emendas-loa__resultado"
    f"?ano={ANO}&orgao={CODIGO_ORGAO}&agruparPor=nomeAutor&pagina=1"
)

# Extração de dados
todos_dfs = []

for pagina in range(1, TOTAL_PAGINAS + 1):
    df = extrair_df_tabela_completa(
        driver,
        "//div[@id='tabela-loa-resultado-por-autor']//table[contains(@class,'g-table')]"
    )
    if not df.empty:
        todos_dfs.append(df)

    if pagina < TOTAL_PAGINAS:
        esperar_elemento(
            driver,
            f"//a[contains(@href, 'pagina={pagina + 1}')]",
            acao="clicar"
        )

driver.quit()

# Junção dos dados
df_final = pd.concat(todos_dfs, ignore_index=True)

# Ajuste das colunas

# Garante que é string
df_final["Autor"] = df_final["Autor"].astype(str)

# Separar nome e partido com coluna auxiliar
df_final[["Nome", "Partido_Estado"]] = df_final["Autor"].str.split(" - ", expand=True)

# Separar partido e estado com auxiliar
df_final[["Partido", "Estado"]] = df_final["Partido_Estado"].str.split(" / ", expand=True)

# Remove a coluna auxiliar
df_final = df_final.drop(columns=["Partido_Estado"])

# Faz a mesma coisa para título e ação
df_final["Título/Subtítulo"] = df_final["Título/Subtítulo"].astype(str)

df_final[["Ação", "Descricao"]] = df_final["Título/Subtítulo"].str.split(" - ", n=1, expand=True)

# Remove prefixo do código de ação
df_final["Ação"] = df_final["Ação"].str.replace(r"^\d{2}\.\.\d+\.", "", regex=True)

# Ajusta a posição das colunas separadas
cols = ["Nome", "Partido", "Estado", "Ação", "Descricao"] + [
    c for c in df_final.columns
    if c not in ["Nome", "Partido", "Estado", "Ação", "Descricao", "Autor", "Título/Subtítulo"]
]

df_final = df_final[cols]

# Ajusta os nomes
df_final = df_final.rename(columns={"Nome": "Autor", "Descricao": "Título/Subtítulo"})

# df_final.to_excel("tabela_emendas_loa_tratada.xlsx", index=False)
print(df_final.columns)
print(df_final)
