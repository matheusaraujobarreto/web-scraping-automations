import pandas

pandas.set_option('display.max_rows', None)  # Mostra todas as linhas
pandas.set_option('display.max_columns', None)  # Mostra todas as colunas
pandas.set_option('display.width', None)  # Ajusta a largura da tela
pandas.set_option('display.max_colwidth', None)  # Mostra o conteúdo completo das células

# Ler as planilhas
df_atualizacoes = pandas.read_excel("relatorio_atualizacoes.xlsx")
df_base = pandas.read_excel("base_registros.xlsx")

# Defino as colunas que quero
colunas_df_atualizacoes = ["Codigo Alterado", "Status Novo", "Numero Processo"]
colunas_df_base = ["CODIGO", "STATUS_REGISTRO", "NUMERO_PROCESSO"]

# Limpo o código da planilha e ajusto para string
df_base["CODIGO"] = df_base["CODIGO"].astype(str).str.replace(r'\D', '', regex=True).str.strip()
df_atualizacoes["Codigo Alterado"] = df_atualizacoes["Codigo Alterado"].astype(str).str.strip()

# Pego os códigos da tabela de atualização e linko com os valores que quero
codigo_status_map = dict(zip(df_atualizacoes["Codigo Alterado"], df_atualizacoes["Status Novo"]))
codigo_processo_map = dict(zip(df_atualizacoes["Codigo Alterado"], df_atualizacoes["Numero Processo"]))

# Mudo o status pelo código
df_base.loc[df_base["CODIGO"].map(codigo_status_map).notna(), "STATUS_REGISTRO"] = df_base["CODIGO"].map(codigo_status_map)
print(df_base["STATUS_REGISTRO"])

# Mudo ou adiciono o processo
df_base.loc[df_base["CODIGO"].map(codigo_processo_map).notna(), "NUMERO_PROCESSO"] = df_base["CODIGO"].map(codigo_processo_map)
print(df_base["NUMERO_PROCESSO"])

# Salvo em uma nova planilha
df_base.to_excel("base_registros_atualizada.xlsx", index=False)