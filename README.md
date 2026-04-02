# Automação e Processamento de Dados

Scripts desenvolvidos para automação de coleta de dados, processamento de informações e integração com sistemas web.

## Sobre Segurança

Os códigos foram reestruturados para não expor:

* URLs reais de sistemas internos
* Identificadores específicos de registros
* Estruturas internas de dados
* Credenciais ou informações sensíveis

Todos os nomes de variáveis, IDs e referências foram substituídos por exemplos genéricos, mantendo a mesma lógica e funcionalidade para fins de estudo.

---

## Estrutura do Projeto

### Projeto_sistema/

Scripts para acesso e coleta de dados via automação web.

* `propostas_parecer.py` - Coleta de informações de registros
* `busca_dados.py` - Extração de dados de formulários e tabelas
* `pegar_dado_pandas.py` - Manipulação de dados com Pandas

### Integracoes_iniciais/

Scripts de integração e extração de dados de diferentes fontes.

* `extrair_tabelas.py` - Extração de tabelas de páginas web
* `falar_com_contatos.py` - Processamento de dados de contatos

### processamento_planilhas/

Scripts para tratamento e consolidação de dados em Excel.

* `att_plan_com_merge.py` - Consolidação de múltiplas planilhas
* `att_planilhas_status_id.py` - Atualização de registros
* `tratar_planilha_emendas.py` - Tratamento de dados
* `pandas_notes.py` - Exemplos e utilidades com Pandas

### Projeto_sistema_api/

Scripts de integração com APIs e processamento de dados.

* `comparar_datas_conven.py` - Análise de datas
* `pegar_dados_especiais.py` - Coleta de dados via requisições
* `Programas_principais/` - Integrações com Google Sheets

---

## Resultados

- Redução de tempo em tarefas manuais de coleta de dados
- Automação de processos repetitivos em múltiplas etapas
- Estruturação de dados para análise em planilhas e relatórios

---

## Tecnologias Utilizadas

* Python 3.x
* Selenium
* Pandas
* OpenPyXL
* Google Sheets API
* WebDriver Manager

---

## Como Usar

### 1. Instalação

```bash
pip install -r requirements.txt
```

### 2. Configuração (Google Sheets)

```bash
# Adicione o arquivo credentials.json na raiz do projeto
# Configure o token.json conforme a documentação oficial
```

---

## Dependências

```
selenium>=4.0
pandas>=1.3.0
openpyxl>=3.0
webdriver-manager>=3.8.0
google-auth>=2.0
google-auth-oauthlib>=0.4.0
google-auth-httplib2>=0.1.0
google-api-python-client>=2.0
```

---

## Notas

* Os scripts são independentes e podem ser executados separadamente
* A automação utiliza navegador visível por padrão
* Os dados são salvos de forma incremental
* Há tratamento básico de erros nos fluxos principais
* Dados sensíveis foram removidos ou substituídos
