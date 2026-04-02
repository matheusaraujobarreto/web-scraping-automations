from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException
import urllib.parse
import time

# Função para não bugar o chrome
def esperar_elemento(driver, seletor, tipo=By.XPATH, tempo=15, acao="clicar"):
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

# Configurações
PERFIL_CHROME = r"C:\selenium_perfil"
NUMERO_DESTINO = "5511999999999"
MENSAGEM = "Olá, isso é uma mensagem automática."

options = Options()
options.add_argument(f"--user-data-dir={PERFIL_CHROME}")
options.add_argument("--start-maximized")
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

# Acessa o app de mensagens
driver.get("https://web.whatsapp.com")

# Clica no botão de nova conversa
esperar_elemento(driver, "//div[@role='button' and @title='Iniciar conversa com um novo contato (CTRL+ALT+S)']")

# Localiza o campo de telefone
input_tel = esperar_elemento(
    driver,
    "//input[@placeholder='Número de telefone']",
    tempo=20,
    acao="visivel"
)

# Digita o telefone e entra na conversa
if input_tel:
    input_tel.clear()
    input_tel.send_keys(NUMERO_DESTINO)
    time.sleep(1)
    input_tel.send_keys(Keys.ENTER)

# Localiza o campo de mensagem
campo_msg = esperar_elemento(
    driver,
    "//div[@id='main']//footer//div[@contenteditable='true' and @aria-placeholder='Digite uma mensagem']",
    tempo=20,
    acao="visivel"
)

# Digita e envia a mensagem
if campo_msg:
    campo_msg.click()
    time.sleep(0.5)
    campo_msg.send_keys(MENSAGEM)
    campo_msg.send_keys("\n")  # ENTER
