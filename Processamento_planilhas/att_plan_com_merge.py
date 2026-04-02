import pandas as pd

# Configurações para mostrar o DataFrame completo
pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
pd.set_option('display.max_colwidth', None)

# Ler planilhas
df_base = pd.read_excel("base_registros.xlsx")
df_atualizacoes = pd.read_excel("relatorio_atualizacoes.xlsx")

# Limpar códigos e converter para string
df_base["CODIGO"] = df_base["CODIGO"].astype(str).str.replace(r'\D', '', regex=True).str.strip()
df_atualizacoes["Codigo Alterado"] = df_atualizacoes["Codigo Alterado"].astype(str).str.replace(r'\D', '', regex=True).str.strip()

# Merge para comparar códigos
df_completo = df_base.merge(
    df_atualizacoes[["Codigo Alterado", "Status Novo", "Numero Processo"]],
    left_on="CODIGO",
    right_on="Codigo Alterado",
    how="left"
)

# Atualizar apenas os valores correspondentes
df_completo["STATUS_REGISTRO"] = df_completo["Status Novo"].combine_first(df_completo["STATUS_REGISTRO"])
df_completo["NUMERO_PROCESSO"] = df_completo["Numero Processo"].combine_first(df_completo["NUMERO_PROCESSO"])

# Remover colunas extras criadas pelo merge
df_completo = df_completo.drop(columns=["Codigo Alterado", "Status Novo", "Numero Processo"])

# Salvar resultado
# df_completo.to_excel("base_registros_atualizada.xlsx", index=False)

print(f"{df_completo["STATUS_REGISTRO"]}.")
print(f"{df_completo["NUMERO_PROCESSO"]}.")