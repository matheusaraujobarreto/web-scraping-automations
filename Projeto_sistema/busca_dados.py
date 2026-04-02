from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException
import pandas as pd
import io

# Configuração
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

# Função de espera universal
def esperar_elemento(driver, seletor, tipo=By.XPATH, tempo=10, acao="clicar", texto_digitar=None):

    wait = WebDriverWait(driver, tempo)
    try:
        if acao == "clicar":
            elemento = wait.until(EC.element_to_be_clickable((tipo, seletor)))
            elemento.click()

        elif acao == "escrever":
            elemento = wait.until(EC.visibility_of_element_located((tipo, seletor)))
            elemento.clear()
            elemento.send_keys(texto_digitar)

        elif acao == "visivel":
            return wait.until(EC.visibility_of_element_located((tipo, seletor)))

        elif acao == "presente":
            return wait.until(EC.presence_of_element_located((tipo, seletor)))

        return True

    except TimeoutException:  # Tempo excedido
        return False
    except ElementClickInterceptedException:
        elemento = driver.find_element(tipo, seletor)
        driver.execute_script("arguments[0].click();", elemento)
        return True

# Função pegar dados desejados de uma tabela
def extrair_multiplos_dados(driver, xpath_da_tabela, lista_de_termos):
    # 1. Captura a tabela e transforma em DataFrame uma única vez (para ser rápido)
    elemento = esperar_elemento(driver, xpath_da_tabela, acao="visivel")
    if not elemento:
        return {"Erro": "Tabela não encontrada"}

    html = elemento.get_attribute('outerHTML')
    df = pd.read_html(io.StringIO(html))[0].astype(str)

    resultados = {}

    # 2. Para cada termo que você pediu, rodamos a lógica de busca
    for termo in lista_de_termos:
        linha_com_valor = df[df.apply(lambda x: x.str.contains(termo, na=False)).any(axis=1)]

        if not linha_com_valor.empty:
            serie_linha = linha_com_valor.iloc[0]

            valor_encontrado = "Não encontrado"
            for valor_celula in reversed(serie_linha.values):
                if termo in valor_celula:
                    valor_encontrado = valor_celula
                    break

            resultados[serie_linha.iloc[0]] = valor_encontrado
        else:
            resultados[termo] = "Não encontrado na tabela"

    return resultados

# Função extrair df com os valores desejados
def extrair_df_valores(driver, xpath_da_tabela, termo_busca):

    try:
        # 1. Captura o HTML e transforma em DataFrame
        elemento = esperar_elemento(driver, xpath_da_tabela, acao="visivel")
        html = elemento.get_attribute('outerHTML')
        df = pd.read_html(io.StringIO(html))[0].astype(str)

        # 2. Cria uma máscara booleana (True/False) para a tabela toda
        # O na=False evita erros em células vazias
        mascara = df.apply(lambda row: row.str.contains(termo_busca, na=False), axis=1)

        # 3. Filtra o DataFrame: mantém a linha se QUALQUER coluna (any) tiver True
        df_filtrado = df[mascara.any(axis=1)]

        return df_filtrado

    except Exception as e:
        print(f"Erro ao filtrar tabela: {e}")
        return pd.DataFrame()  # Retorna um DF vazio em caso de erro

# Função pegar colunas de tabela por valor definido
def filtrar_tabela_e_colunas(driver, xpath_da_tabela, termo_busca, colunas_desejadas):

    try:
        elemento = esperar_elemento(driver, xpath_da_tabela, acao="visivel")
        html = elemento.get_attribute('outerHTML')
        df = pd.read_html(io.StringIO(html))[0].astype(str)

        mascara = df.apply(lambda row: row.str.contains(termo_busca, na=False), axis=1)
        df_filtrado = df[mascara.any(axis=1)]

        df_final = df_filtrado[colunas_desejadas]

        return df_final

    except KeyError as e:
        return f"Erro: Uma das colunas não foi encontrada: {e}"
    except Exception as e:
        return pd.DataFrame()

opcoes_acesso = [
    {
        "nome": "Consultar Instrumentos",
        "Xpath": "//a[contains(@href, 'ConsultarInstrumento')]"
    },
    {
        "nome": "Consultar Programas",
        "Xpath": "//a[contains(@href, 'ConsultarPrograma')]"
    },
    {
        "nome": "Cadastramento de Proponente",
        "Xpath": "//a[contains(@href, 'cadastro-proponente')]"
    },
    {
        "nome": "Consultar Proponente",
        "Xpath": "//a[contains(@href, 'consulta-proponente')]"
    },
    {
        "nome": "Consultar Propostas",
        "Xpath": "//a[contains(@href, 'ConsultarProposta')]"
    },
    {
        "nome": "Cotação de Preços",
        "Xpath": "//a[contains(@href, 'ListarCotacao')]"
    },
    {
        "nome": "Denúncias e Manifestações",
        "Xpath": "//a[contains(@href, 'manifestacoes')]"
    },
    {
        "nome": "Listar Chamamento Público disponível por Órgão",
        "Xpath": "//a[contains(@href, 'op=disp')]"
    },
    {
        "nome": "Listar Chamamento Público por Ano",
        "Xpath": "//a[contains(@href, 'op=ano')]"
    },
    {
        "nome": "Listar Chamamento Público por Órgão",
        "Xpath": "//a[contains(@href, 'op=org')]"
    },
    {
        "nome": "Consultar Adimplência",
        "Xpath": "//a[contains(@href, 'ConsultaAdimplencia')]"
    },
    {
        "nome": "Consultar Registro de Irregularidades",
        "Xpath": "//a[contains(@href, 'listarIrregularidade')]"
    },
    {
        "nome": "Extrato de Verificação de Regularidade",
        "Xpath": "//a[contains(@href, 'ExtratoIrregularidade')]"
    }
]

# Painel de escolha do sistema
for i, opcao in enumerate(opcoes_acesso):
    print(f"{i+1} - {opcao['nome']}")

escolha = int(input("Digite o número da opção: "))

# Acesso ao portal público
driver.get("https://www.sistema-exemplo.gov.br/acesso-livre")

# Caso haja cookies
esperar_elemento(driver, "btn-accept", tipo=By.CLASS_NAME, tempo=3, acao="clicar")

# Acessa o módulo escolhido sem "atropelar" a conexão
esperar_elemento(driver, opcoes_acesso[escolha]['Xpath'], acao="clicar")
driver.switch_to.window(driver.window_handles[-1])

# Insiro o número de registro desejado
driver.find_element(By.ID, "consultarNumeroRegistro").send_keys("000001/2025", Keys.ENTER)

# Acesso ao registro
driver.find_element(By.XPATH, "//div[@class='nomeEntidade']//a").click()

# Acesso à área do dado que quero

# Seção Principal
driver.find_element(By.ID, "div_secao_principal").click()
# Subseção de Detalhamento
driver.find_element(By.ID, "menu_link_secao_principal_detalhamento").click()

TERMO_BUSCA = "100.000"
XPATH_TABELA = "//div[@id='resumoValores']//table[@id='dados']"

print(extrair_multiplos_dados(driver, XPATH_TABELA, [TERMO_BUSCA]))
print(extrair_df_valores(driver, XPATH_TABELA, TERMO_BUSCA))
print(filtrar_tabela_e_colunas(driver, XPATH_TABELA, TERMO_BUSCA, ["Valor total"]))
driver.quit()