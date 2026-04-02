from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from undetected_chromedriver import Chrome, ChromeOptions
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException
import pandas as pd
from time import sleep


class PortalScraper(Chrome):
    def __init__(self, options=None, user_data_dir=None, driver_executable_path=None, browser_executable_path=None, port=0, enable_cdp_events=False, desired_capabilities=None, advanced_elements=False, keep_alive=True, log_level=0, headless=False, version_main=144, patcher_force_close=False, suppress_welcome=True, use_subprocess=True, debug=False, no_sandbox=True, user_multi_procs=False, **kw):
        super().__init__(options, user_data_dir, driver_executable_path, browser_executable_path, port, enable_cdp_events, desired_capabilities, advanced_elements, keep_alive, log_level, headless, version_main, patcher_force_close, suppress_welcome, use_subprocess, debug, no_sandbox, user_multi_procs, **kw)
        self.get("https://sistema-exemplo.gov.br/login/")
        input("Pressione o Enter após o login:")

# Configuração
options = ChromeOptions()
options.add_experimental_option("detach", True)

driver = PortalScraper(
    headless=False,
    version_main=145,
    use_subprocess=True
)

# Após o Enter, segue a automação
wait = WebDriverWait(driver, 30)

pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
pd.set_option('display.max_colwidth', None)

# Função anti-crash
def esperar_elemento(driver, seletor, tipo=By.XPATH, tempo=60, acao="clicar"):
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

# Acessa o portal de consulta
driver.get("https://sistema-exemplo.gov.br/portal/plano-acao/consulta")

# Login
try:
    esperar_elemento(driver, '/html/body/transferencia-especial-root/br-main-layout/br-header/header/div/div[1]/div/div[2]/div[3]/div/button/span')
except:
    driver.refresh()
    esperar_elemento(driver, '/html/body/transferencia-especial-root/br-main-layout/br-header/header/div/div[1]/div/div[2]/div[3]/div/button/span')

# Acessa o menu de plano de ação
esperar_elemento(driver, '/html/body/transferencia-especial-root/br-main-layout/br-header/header/div/div[2]/div/div[1]/button/span')

esperar_elemento(driver, '/html/body/transferencia-especial-root/br-main-layout/div/div/div/div/br-side-menu/nav/div[3]/a/span[2]')

# Dentro do plano de ação

# Abre o painel de filtros
esperar_elemento(driver, '/html/body/transferencia-especial-root/br-main-layout/div/div/div/main/transferencia-especial-main/transferencia-plano-acao/transferencia-plano-acao-consulta/br-table/div/div/div/button')

# Seleciona filtro desejado
esperar_elemento(driver, '/html/body/transferencia-especial-root/br-main-layout/div/div/div/main/transferencia-especial-main/transferencia-plano-acao/transferencia-plano-acao-consulta/br-table/div/br-fieldset/fieldset/div[2]/form/div[4]/div[2]/label')

# Aplica o filtro
esperar_elemento(driver, '/html/body/transferencia-especial-root/br-main-layout/div/div/div/main/transferencia-especial-main/transferencia-plano-acao/transferencia-plano-acao-consulta/br-table/div/br-fieldset/fieldset/div[2]/form/div[5]/div/button[2]')

# Exporta os dados do plano de ação
esperar_elemento(driver, '/html/body/transferencia-especial-root/br-main-layout/div/div/div/main/transferencia-especial-main/transferencia-plano-acao/transferencia-plano-acao-consulta/br-table/div/div/div/br-table-export/div/div/button[2]/i')
