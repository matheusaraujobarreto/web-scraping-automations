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
from datetime import datetime
from selenium.common.exceptions import StaleElementReferenceException
import time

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

# Função de ajuste de datas
def ajuste_data(data_str):
    if not data_str:
        return None
    try:
        return datetime.strptime(data_str, "%d/%m/%Y %H:%M:%S").date()
    except ValueError:
        return None

# Função anti-crash
def esperar_elemento(driver, seletor, tipo=By.XPATH, tempo=60, acao="clicar"):
    wait = WebDriverWait(driver, tempo)

    try:
        if acao == "clicar":
            elemento = wait.until(EC.element_to_be_clickable((tipo, seletor)))
            elemento.click()
            return elemento

        elif acao == "visivel":
            return wait.until(EC.visibility_of_element_located((tipo, seletor)))

        elif acao == "presente":
            return wait.until(EC.presence_of_element_located((tipo, seletor)))

    except (TimeoutException, StaleElementReferenceException):
        return None

def clicar_primeira_linha(driver):
    for tentativa in range(3):
        try:
            # Espera a tabela
            tabela = WebDriverWait(driver, 20).until(
                EC.presence_of_element_located((By.XPATH, '//siconv-table//table/tbody'))
            )

            # Primeira linha
            linha = tabela.find_elements(By.TAG_NAME, 'tr')[0]

            # Coluna 9 (índice 8)
            coluna = linha.find_elements(By.TAG_NAME, 'td')[8]

            # Tenta achar link ou ícone
            botao = coluna.find_element(By.XPATH, './/a | .//i')

            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", botao)
            time.sleep(0.3)

            botao.click()
            return True

        except StaleElementReferenceException:
            time.sleep(1)

        except Exception as e:
            print("Erro ao clicar na linha:", e)
            return False

# Números dos instrumentos a consultar
instrumentos = [000001]  # exemplo
resultados = []

# Acessa o portal de acesso público
driver.get("https://www.sistema-exemplo.gov.br/acesso-livre")

# Aceita os cookies
driver.find_element(By.CLASS_NAME, "btn-accept").click()

# Acessa instrumentos
esperar_elemento(driver, '//*[@id="parent-fieldname-text"]/p[1]/span/a')

# Troca de aba
driver.switch_to.window(driver.window_handles[-1])

# Loop para cada instrumento selecionado
for instrumento in instrumentos:
    campo = esperar_elemento(driver, '//*[@id="consultarNumeroInstrumento"]', acao="visivel")
    campo.send_keys(f"{instrumento}")
    campo.send_keys(Keys.ENTER)

    # Entra no instrumento
    esperar_elemento(driver, '//*[@id="tbodyrow"]/tr/td[4]/div/a')

    # Seção de execução
    esperar_elemento(driver, '//*[@id="div_secao_execucao"]/span/span')

    # Verificação de resultado do processo licitatório
    esperar_elemento(driver, '//*[@id="menu_link_secao_execucao_resultado_licitacao"]/div/span/span')

    try:

        # Clica na primeira linha da licitação
        if not clicar_primeira_linha(driver):
            continue

        # Quadro de resumo
        esperar_elemento(driver, '/html/body/vrpl-root/vrpl-main/div[3]/vrpl-detalhar/siconv-fieldset/div/div[2]/ul/li[6]/a')

        # Inicialização das datas
        data_anexo = None
        data_historico = None
        data_obras = None
        data_mais_recente = None

        try:
            tabela_anexos = esperar_elemento(driver, '//vrpl-anexo//siconv-table//table/tbody/tr[1]/td[3]', acao='visivel', tempo=5)

            if tabela_anexos:
                data_anexo = tabela_anexos.text.strip()
                print("Data do anexo:", data_anexo)
            else:
                print("Sem dados de anexos.")

        except Exception as e:
            print("Erro ao ler tabela de anexos:", e)

        try:
            tabela_historico = esperar_elemento(driver, '(//siconv-table//table)[2]//tbody/tr[1]/td[1]', acao='visivel')

            if tabela_historico:
                data_historico = tabela_historico.text.strip()
                print("Data do histórico:", data_historico)
            else:
                print("Sem dados de histórico.")

        except Exception as e:
            print("Erro ao ler tabela de histórico:", e)

        # Segunda parte da busca

        # Voltar para busca
        esperar_elemento(driver, '//*[@id="INSTRUMENTOS"]')
        esperar_elemento(driver, '//*[@id="contentMenuInterno"]/div/div/ul/li/a')

        campo_2 = esperar_elemento(driver, '//*[@id="consultarNumeroInstrumento"]', acao="visivel")
        campo_2.send_keys(f"{instrumento}")
        campo_2.send_keys(Keys.ENTER)

        # Entra no instrumento
        esperar_elemento(driver, '//*[@id="tbodyrow"]/tr/td[4]/div/a')

        # Seção de execução
        esperar_elemento(driver, '//*[@id="div_secao_execucao"]/span/span')

        # Acompanhamento de obras
        esperar_elemento(driver, '//*[@id="menu_link_secao_execucao_acompanhamento_obras"]/div/span/span')

        # Mais detalhes
        esperar_elemento(driver, '/html/body/app-root/app-template-principal/app-dados-gerais-acompanhamento/div/div/div/siconv-fieldset/div/div[2]/siconv-table/div/table/tbody/tr[2]/td[2]/i')

        # Histórico
        historico = esperar_elemento(driver,
            '/html/body/app-root/app-template-principal/app-template-dados-contrato'
            '/div/app-listagem-medicao/div/siconv-tab-set/ul/li[2]/a', acao='visivel')

        # Clicar na aba histórico
        driver.execute_script("arguments[0].click();", historico)

        # Esperar a tabela popular
        WebDriverWait(driver, 30).until(
            EC.presence_of_element_located(
                (By.XPATH, '//siconv-table//table/tbody/tr')
            )
        )

        # Pegar o dado da tabela
        try:
            tabela_obras = driver.find_element(
                By.XPATH, '(//siconv-table//table/tbody/tr)[1]/td[1]'
            )
            data_obras = tabela_obras.text.strip()
            print("Data histórico obras:", data_obras)
        except:
            data_obras = None
            print("Tabela carregou mas sem dados")

        datas_com_origem = [
            ("anexos", ajuste_data(data_anexo)),
            ("historico", ajuste_data(data_historico)),
            ("obras", ajuste_data(data_obras)),
        ]

        datas_validas = [(origem, data) for origem, data in datas_com_origem if data is not None]

        if datas_validas:
            aba_escolhida, data_mais_recente = max(datas_validas, key=lambda x: x[1])
        else:
            aba_escolhida = None
            data_mais_recente = None

        # Salva os dados
        resultados.append({
            "numero_instrumento": instrumento,
            "data_mais_recente": data_mais_recente if data_mais_recente else "",
            "origem_data": aba_escolhida
        })

        # Voltar para busca
        esperar_elemento(driver, '//*[@id="INSTRUMENTOS"]')
        esperar_elemento(driver, '//*[@id="contentMenuInterno"]/div/div/ul/li/a')

    except:
        # Voltar para busca
        esperar_elemento(driver, '//*[@id="INSTRUMENTOS"]')
        esperar_elemento(driver, '//*[@id="contentMenuInterno"]/div/div/ul/li/a')
        print("Erro ao processar instrumento")
        continue

df = pd.DataFrame(resultados)
df.to_excel("instrumentos_datas.xlsx", index=False)
print("Planilha gerada com sucesso!")
print(df)