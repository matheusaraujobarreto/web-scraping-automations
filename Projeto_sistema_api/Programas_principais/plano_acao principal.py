from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium import webdriver
import pandas as pd
import time
import numpy as np
import concurrent.futures
from datetime import datetime


class DataScraper(webdriver.Chrome):
    def __init__(self, options=None, service=None, keep_alive=True):
        options = webdriver.ChromeOptions()
        prefs = {'profile.managed_default_content_settings': {'images': 2, 'popups': 2, 'background_sync': 2, 'autofill': 2}}
        options.add_experimental_option('prefs', prefs)
        # service = Service(ChromeDriverManager().install())
        super().__init__(service=service, options=options, keep_alive=keep_alive)

    def finalidade(self):
        while True:
            try:
                if "Desculpe, não foi possível prosseguir com a operação. Por favor tente novamente mais tarde." in self.page_source:
                    time.sleep(30)
                    self.refresh()
                tb_finalidade = WebDriverWait(self, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'ngx-datatable[class="ngx-datatable material fixed-header virtualized scroll-horz"] div datatable-body datatable-selection datatable-scroller')))
                item_tb = WebDriverWait(tb_finalidade, 10).until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, 'datatable-row-wrapper')))
                finalidade_lista = []

                for item in item_tb:
                    finalidade_lista.append(item.text)

                finalidade = " | ".join(finalidade_lista).replace("°", " ").replace("'", "").replace("'", "").replace("ˈ", "").replace("ꞌ", "")
                return finalidade
            except:
                pass

    def situacao(self):
        Situacao = ""
        while Situacao == "":
            if "Desculpe, não foi possível prosseguir com a operação. Por favor tente novamente mais tarde." in self.page_source:
                time.sleep(30)
                self.refresh()
            Situacao = WebDriverWait(self, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'input[type="text"]')))
            Situacao = Situacao.get_attribute('value')

        Situacao = WebDriverWait(self, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'input[type="text"]')))
        Situacao = Situacao.get_attribute('value')

        return Situacao

    def banco_agen_conta(self):
        banco = ""
        agencia = ""
        conta = ""
        while banco == "" and agencia == "" and conta == "":
            if "Desculpe, não foi possível prosseguir com a operação. Por favor tente novamente mais tarde." in self.page_source:
                time.sleep(30)
                self.refresh()
            banco = WebDriverWait(self, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'br-input[label="Banco"] input')))
            banco = banco.get_attribute('value')

            agencia = WebDriverWait(self, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'br-input[label="Agência"] input')))
            agencia = agencia.get_attribute('value')

            conta = WebDriverWait(self, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'br-input[label="Conta"] input')))
            conta = conta.get_attribute('value')

        banco = WebDriverWait(self, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'br-input[label="Banco"] input')))
        banco = banco.get_attribute('value')

        agencia = WebDriverWait(self, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'br-input[label="Agência"] input')))
        agencia = agencia.get_attribute('value')

        conta = WebDriverWait(self, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'br-input[label="Conta"] input')))
        conta = conta.get_attribute('value')

        return [banco, agencia, conta]

    def objeto_data_total(self):
        objeto = ""
        data = ""
        Total = ""
        while objeto == "" and data == "" and Total == "":
            if "Desculpe, não foi possível prosseguir com a operação. Por favor tente novamente mais tarde." in self.page_source:
                time.sleep(120)
                self.refresh()
            objeto = WebDriverWait(self, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'datatable-body-cell>div[class="datatable-body-cell-label"]>span[title]'))).text.replace("°", " ").replace("'", "").replace("'", "").replace("ˈ", "").replace("ꞌ", "")
            data = WebDriverWait(self, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'div[class="h4 p-0 m-0"]>div[class="h4 p-0 m-0"]'))).text
            Total = WebDriverWait(self, 10).until(EC.presence_of_element_located((By.XPATH, '/html/body/transferencia-especial-root/br-main-layout/div/div/div/main/transferencia-especial-main/transferencia-plano-acao/transferencia-cadastro/br-tab-set/div/nav/transferencia-plano-acao-plano-trabalho/transferencia-plano-trabalho-resumo/div/div[5]/div/div/div[2]'))).text

        objeto = WebDriverWait(self, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'datatable-body-cell>div[class="datatable-body-cell-label"]>span[title]'))).text.replace("°", " ").replace("'", "").replace("'", "").replace("ˈ", "").replace("ꞌ", "")
        data = WebDriverWait(self, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'div[class="h4 p-0 m-0"]>div[class="h4 p-0 m-0"]'))).text
        Total = WebDriverWait(self, 10).until(EC.presence_of_element_located((By.XPATH, '/html/body/transferencia-especial-root/br-main-layout/div/div/div/main/transferencia-especial-main/transferencia-plano-acao/transferencia-cadastro/br-tab-set/div/nav/transferencia-plano-acao-plano-trabalho/transferencia-plano-trabalho-resumo/div/div[5]/div/div/div[2]'))).text

        return [objeto, data, Total]

    def indicador(self):
        while True:
            try:
                if "Desculpe, não foi possível prosseguir com a operação. Por favor tente novamente mais tarde." in self.page_source:
                    time.sleep(30)
                    self.refresh()
                selecao_radio = WebDriverWait(self, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'br-radio[formcontrolname="isRecursosIndicados"]')))
                inputs = WebDriverWait(selecao_radio, 10).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'input')))

                for valor in inputs:
                    valor = valor.get_attribute('value')
                    if valor == 'true':
                        indicados_orcamento_proprio = "Sim"
                        break
                    elif valor == 'false':
                        indicados_orcamento_proprio = "Não"
                        break
                    else:
                        indicados_orcamento_proprio = "Vazio"

                return indicados_orcamento_proprio
            except:
                pass

    def meta(self):
        while True:
            try:
                if "Desculpe, não foi possível prosseguir com a operação. Por favor tente novamente mais tarde." in self.page_source:
                    time.sleep(120)
                    self.refresh()
                bt_detalhar = WebDriverWait(self, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'datatable-scroller'))).find_element(By.CSS_SELECTOR, 'div>button[tooltip="Detalhar"]')
                bt_detalhar.click()
                time.sleep(3)
                break
            except:
                pass

        while True:
            try:
                if "Desculpe, não foi possível prosseguir com a operação. Por favor tente novamente mais tarde." in self.page_source:
                    time.sleep(30)
                    self.refresh()
                tb_meta = WebDriverWait(self, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'br-fieldset[fieldsettitle="Metas do Executor"] fieldset div[class="row"]>div[class="col-sm-12"] br-table')))
                meta_itens = WebDriverWait(tb_meta, 10).until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, 'datatable-selection>datatable-scroller>datatable-row-wrapper')))
                meta = []

                for item in meta_itens:
                    item = item.text.split('\n')
                    item_tratado = " / ".join([item[i] for i in [1, 2]])
                    meta.append(item_tratado)

                meta = ", ".join(meta).replace("°", " ").replace("'", "").replace("'", "").replace("ˈ", "").replace("ꞌ", "")

                return meta
            except:
                pass

    def analise(self):
        if "Desculpe, não foi possível prosseguir com a operação. Por favor tente novamente mais tarde." in self.page_source:
            time.sleep(120)
            self.refresh()
        time.sleep(3)
        itens = self.find_elements(By.CSS_SELECTOR, 'div[class="datatable-row-center datatable-row-group"]>datatable-body-cell')
        orgao_responsavel = "Não"

        for item in itens:
            if "Órgão Responsável" in item.text.strip():
                orgao_responsavel = "Sim"

        return orgao_responsavel

    def documentos_habeis(self):
        time.sleep(1)

        while True:
            try:
                if "Desculpe, não foi possível prosseguir com a operação. Por favor tente novamente mais tarde." in self.page_source:
                    time.sleep(30)
                    self.refresh()

                nr = WebDriverWait(self, 10).until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, 'ngx-datatable[brngxtableresizewatcher]')))
                if len(nr) > 1:
                    tabela = WebDriverWait(self, 10).until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, 'ngx-datatable[brngxtableresizewatcher]')))[1]
                    itens = WebDriverWait(tabela, 10).until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, 'datatable-scroller datatable-body-row')))
                    for item in itens:
                        item = item.text.split('\n')
                        empenho = item[0]
                        valor = item[3]
                        ob = item[5]

                    return [empenho, valor, ob]
                else:
                    return ["-", "-", "-"]
            except:
                pass

    def Main(self, planilha):

        def remove_illegal_chars(value):
            if isinstance(value, str):
                return ''.join(ch for ch in value if ch == '\t' or ch == '\n' or ch == '\r' or '\x20' <= ch <= '\uFFFF')
            return value

        Instrumento = planilha

        df = pd.DataFrame()
        df["Código"] = ""
        df["Situação"] = ""
        df["Banco"] = ""
        df["Conta"] = ""
        df["Agência"] = ""
        df["Orçamento próprio do Beneficiário"] = ""
        df["Total do Plano de Ação"] = ""
        df["Objeto"] = ""
        df["Data Inicio"] = ""
        df["Data Fim"] = ""
        df["Finalidades"] = ""
        df["Metas"] = ""
        df["Orgao Responsavel"] = ""
        df["Empenho"] = ""
        df["Valor"] = ""
        df["Ordem de pagamento"] = ""
        df["Data carga"] = ""

        data_hoje = datetime.now().strftime("%d/%m/%Y, %H:%M")
        cont = 0

        for ind, linha in Instrumento.iterrows():

            try:
                numero = linha["Código"].split('-')[-1]

                self.get(f"https://especiais.transferegov.sistema.gov.br/transferencia-especial/plano-acao/detalhe/{numero}/dados-basicos")
                banco = self.banco_agen_conta()

                self.get(f"https://especiais.transferegov.sistema.gov.br/transferencia-especial/plano-acao/detalhe/{numero}/dados-orcamentarios")
                documentos = self.documentos_habeis()

                self.get(f"https://especiais.transferegov.sistema.gov.br/transferencia-especial/plano-acao/detalhe/{numero}/plano-trabalho")
                situacao = self.situacao()
                objeto = self.objeto_data_total()
                indicador = self.indicador()
                meta = self.meta()
                finalidade = self.finalidade()

                self.get(f"https://especiais.transferegov.sistema.gov.br/transferencia-especial/plano-acao/detalhe/{numero}/analise")
                orgao_responsavel = self.analise()

                df.at[ind, 'Código'] = linha["Código"]
                df.at[ind, 'Situação'] = situacao
                df.at[ind, 'Banco'] = banco[0]
                df.at[ind, 'Agência'] = banco[1]
                df.at[ind, 'Conta'] = banco[2]
                df.at[ind, 'Orçamento próprio do Beneficiário'] = indicador
                df.at[ind, 'Total do Plano de Ação'] = objeto[2]
                df.at[ind, 'Data Inicio'] = objeto[1].split("-")[0]
                df.at[ind, 'Data Fim'] = objeto[1].split("-")[1]
                df.at[ind, 'Finalidades'] = finalidade
                df.at[ind, 'Metas'] = meta
                df.at[ind, 'Empenho'] = documentos[0]
                df.at[ind, 'Valor'] = documentos[1]
                df.at[ind, 'Ordem de pagamento'] = documentos[2]
                df.at[ind, 'Objeto'] = objeto[0]
                df.at[ind, 'Orgao Responsavel'] = orgao_responsavel
                df.at[ind, 'Data carga'] = data_hoje
                cont += 1
                try:
                    if cont % 500 == 0:
                        df.to_excel(f"Temp/Resultado_temporario_{datetime.now().strftime('%d-%m-%Y')}.xlsx", index=False, engine="xlsxwriter")
                except Exception as e:
                    print(e)
                    pass
                print(ind + 1, "/", Instrumento["Código"].count(), " - ", linha["Código"])
            except Exception as e:
                print(e)
                with open(f'Codigo_erro_{datetime.now().strftime("%d-%m-%Y")}.txt', 'a') as er:
                    er.write(f"{str(numero)}\n")
                print("\n", "______________________________________ERRO______________________________________", "\n")
                df.at[ind, 'Código'] = linha["Código"]
                df.at[ind, 'Situação'] = " "
                df.at[ind, "Banco"] = " "
                df.at[ind, "Agência"] = " "
                df.at[ind, "Conta"] = " "
                df.at[ind, 'Orçamento próprio do Beneficiário'] = " "
                df.at[ind, 'Total do Plano de Ação'] = " "
                df.at[ind, 'Data Inicio'] = " "
                df.at[ind, 'Data Fim'] = " "
                df.at[ind, 'Finalidades'] = " "
                df.at[ind, 'Metas'] = " "
                df.at[ind, 'Objeto'] = " "
                df.at[ind, 'Empenho'] = " "
                df.at[ind, 'Valor'] = " "
                df.at[ind, 'Ordem de pagamento'] = " "
                df.at[ind, 'Orgao Responsavel'] = " "
                df.at[ind, 'Data carga'] = " "
                continue

        df["Metas"] = df["Metas"].apply(remove_illegal_chars)
        df.to_excel(f"saida/Resultado_{datetime.now().strftime('%d-%m-%Y')}.xlsx", index=False)
        return df


class PlanilhaDividida:
    def __init__(self, arquivo):
        self.df_entrada = pd.read_excel(arquivo, engine='openpyxl', dtype=str)

    def dividir_planilha(self, partes):
        return np.array_split(self.df_entrada, partes)

    def MultiThread(self):
        janela = 1
        with concurrent.futures.ThreadPoolExecutor(janela) as executor:
            resultado = [executor.submit(DataScraper().Main, partes) for partes in self.dividir_planilha(janela)]
            array = []
            for item in concurrent.futures.as_completed(resultado):
                array.append(item.result())

        df_final = pd.concat(array, ignore_index=True)
        df_final.to_excel("saida/Resultado_Final.xlsx", index=False)


if __name__ == "__main__":
    Consulta = PlanilhaDividida("Entrada/Arquivo_entrada.xlsx")
    Consulta.MultiThread()