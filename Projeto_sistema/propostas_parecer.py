from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException
import pandas as pd
import os
import io
import csv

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

def salvar_parcial(resultados, arquivo):
    df_novo = pd.DataFrame(resultados)

    if os.path.exists(arquivo):
        df_existente = pd.read_excel(arquivo)
        df_final = pd.concat([df_existente, df_novo], ignore_index=True)
    else:
        df_final = df_novo

    df_final.to_excel(arquivo, index=False)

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

# Registros a processar
dados_csv = []
with open("lista_registros.csv", newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=',')
    for linha in reader:
        dados_csv.append(linha)
    registros = [item for linha in dados_csv for item in linha]
resultados = []

# Abre o portal de acesso
driver.get("https://www.sistema-exemplo.gov.br/acesso-livre")

# Aceita os cookies
driver.find_element(By.CLASS_NAME, "btn-accept").click()

# Acessa aba de consulta de registros
driver.find_element(
    By.XPATH,
    "//a[contains(@href, 'ConsultarRegistro')]"
).click()

# Troca de aba
driver.switch_to.window(driver.window_handles[-1])

# Contadores de progresso e controle de salvamento
c = 1
contador = 0

# Loop para todos os registros
for registro in registros:
    try:  # Tenta acessar o registro
        contador += 1
        print(f"Faltam {len(registros) - c} registros")
        c = c + 1
        print("Pegando registro:", registro)

        # Limpa campo antes de digitar
        campo = esperar_elemento(driver, "consultarNumeroRegistro", tipo=By.ID, acao="visivel")

        # Digita o registro
        campo.send_keys(registro, Keys.ENTER)
        print(f"Registro: {registro}")

        # Aguarda carregamento da tabela de resultados
        esperar_elemento(driver, '//*[@id="tbodyrow"]', acao="presente")

        # Verifica se possui parecer
        tem_parecer = driver.find_element(
            By.XPATH,
            '//*[@id="tbodyrow"]/tr/td[5]/div/a'
        ).text

        print(f"tem_parecer: {tem_parecer}")

        if tem_parecer.upper() == "NÃO":  # Verifica se tem ou não parecer
            resultados.append({
                "registro": registro,
                "tem_parecer": f"{tem_parecer}",
                "Lista_Pareceres_Registro_data": None,
                "Lista_Pareceres_Registro_responsavel": None,
                "Lista_Pareceres_Plano_Trabalho_data": None,
                "Lista_Pareceres_Plano_Trabalho_responsavel": None
            })
            if contador % 100 == 0:
                print(f"Salvando {contador} registros")
                salvar_parcial(resultados, "registros-parecer.xlsx")
                resultados.clear()
            esperar_elemento(driver, '//*[@id="breadcrumbs"]/a[2]')
            continue

        # Acessa o registro
        acesso_registro = esperar_elemento(driver, "//div[@class='nomeEntidade']//a")

        # Seção principal
        acesso_secao = esperar_elemento(driver, '//*[@id="div_secao_principal"]/span/span')

        # Parecer
        parecer = esperar_elemento(driver, '//*[@id="menu_link_secao_principal_parecer"]/div/span/span')

        # Parecer do registro
        container = esperar_elemento(driver, '//*[@id="listaParecerRegistro"]', acao="visivel")
        tabelas1 = container.find_elements(By.TAG_NAME, "table")
        linhas_lpr = []
        if not tabelas1:
            print("[PARECER REGISTRO] sem tabela")
            data1 = ""
            resp1 = ""
        else:
            tabela1 = tabelas1[0]
            linhas_lpr = tabela1.find_elements(By.XPATH, ".//tbody/tr")

        datas1 = []
        # Loop para as linhas da tabela
        for tr in linhas_lpr:
            tds = tr.find_elements(By.TAG_NAME, "td")
            if not tds:
                continue

            data_txt = tds[0].text.strip().split()[0]  # Pega a data no formato correto

            if "/" not in data_txt:
                continue

            partes = data_txt.split("/")

            try:
                dia, mes, ano = map(int, partes)  # Junta a data para análise
            except:
                continue

            datas1.append((ano, mes, dia, tr))

        # Verifica qual a data mais recente
        if datas1:
            linha = max(datas1, key=lambda x: (x[0], x[1], x[2]))[3]
            tds = linha.find_elements(By.TAG_NAME, "td")

            data1 = tds[0].text.strip()
            resp1 = tds[2].text.strip()

            print("[PARECER REGISTRO] DATA:", data1)
            print("[PARECER REGISTRO] RESP:", resp1)
        else:
            data1 = ""
            resp1 = ""
            print("[PARECER REGISTRO] Nenhuma data válida")

        # Parecer do plano de trabalho
        container2 = esperar_elemento(driver, '//*[@id="tituloListagem"]', acao="visivel")
        tabelas2 = container2.find_elements(By.TAG_NAME, "table")
        linhas_lppt = []
        if not tabelas2:
            print("[PLANO TRABALHO] sem tabela")
            data2 = ""
            resp2 = ""
            linhas_lppt = []
        else:
            tabela2 = tabelas2[0]
            linhas_lppt = tabela2.find_elements(By.XPATH, ".//tbody/tr")

        print("[PLANO TRABALHO] Total linhas:", len(linhas_lppt))

        datas2 = []

        for tr in linhas_lppt:
            tds = tr.find_elements(By.TAG_NAME, "td")
            if not tds:
                continue

            data_txt = tds[0].text.strip().split()[0]

            if "/" not in data_txt:
                continue

            partes = data_txt.split("/")

            try:
                dia, mes, ano = map(int, partes)
            except:
                continue

            datas2.append((ano, mes, dia, tr))

        if datas2:
            linha2 = max(datas2, key=lambda x: (x[0], x[1], x[2]))[3]
            tds2 = linha2.find_elements(By.TAG_NAME, "td")

            data2 = tds2[0].text.strip()
            resp2 = tds2[2].text.strip()

            print("[PLANO TRABALHO] DATA:", data2)
            print("[PLANO TRABALHO] RESP:", resp2)
        else:
            data2 = ""
            resp2 = ""
            print("[PLANO TRABALHO] Nenhuma data válida")

        # Salvar os dados
        resultados.append({
            "registro": registro,
            "tem_parecer": f"{tem_parecer}",
            "Lista_Pareceres_Registro_data": data1 if data1 else None,
            "Lista_Pareceres_Registro_responsavel": resp1 if resp1 else None,
            "Lista_Pareceres_Plano_Trabalho_data": data2 if data2 else None,
            "Lista_Pareceres_Plano_Trabalho_responsavel": resp2 if resp2 else None
        })

        # Volta para busca
        esperar_elemento(driver, '//*[@id="breadcrumbs"]/a[2]')

    except Exception as e:  # Se der erro, mostra o erro e volta à busca
        print(f"Erro no registro {registro}")
        print(f"Tipo: {type(e).__name__}")
        print(e)
        esperar_elemento(driver, '//*[@id="breadcrumbs"]/a[2]')
        continue

df = pd.DataFrame(resultados)

if resultados:
    print("Salvando todos os dados")
    salvar_parcial(resultados, "registros-parecer.xlsx")
