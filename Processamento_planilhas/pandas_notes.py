import pandas as pd

#-------------------------------------------------------
# Lê a planilha Excel e cria um DataFrame
df = pd.read_excel("planilha_pandas.xlsx")
print("-" * 50)
print("Comando usado: df = pd.read_excel('planilha_pandas.xlsx')")
print("Planilha original carregada:")
print(df, "\n")

#-------------------------------------------------------
# Alterar o valor de uma célula específica
df.at[2, "Nome"] = "Joao"
print("-" * 50)
print("Comando usado: df.at[2, 'Nome'] = 'Joao'")
print("Após alterar o nome da linha 2 para 'Joao':")
print(df, "\n")

#-------------------------------------------------------
# Alterar valor em uma coluna com base em uma condição
df.loc[df["ID"] == 3, "Idade"] = 18
print("-" * 50)
print("Comando usado: df.loc[df['ID'] == 3, 'Idade'] = 18")
print("Após alterar a idade do ID 3 para 18:")
print(df, "\n")

#-------------------------------------------------------
# Selecionar um intervalo de linhas (linhas 1 e 2)
print("-" * 50)
print("Comando usado: df.iloc[1:3]")
print("Selecionando intervalo de linhas 1 a 2:")
print(df.iloc[1:3], "\n")

#-------------------------------------------------------
# Selecionar intervalo de linhas e colunas específicas
df_intervalo = df.loc[1:4, ["Nome", "Idade"]]
print("-" * 50)
print("Comando usado: df_intervalo = df.loc[1:4, ['Nome','Idade']]")
print("Selecionando linhas 1 a 4 e colunas 'Nome' e 'Idade':")
print(df_intervalo, "\n")

# Selecionando um intervalo dentro do df_intervalo
print("-" * 50)
print("Comando usado: df_intervalo.iloc[1:3]")
print("Selecionando linhas 1 a 2 do intervalo acima:")
print(df_intervalo.iloc[1:3], "\n")

#-------------------------------------------------------
# Selecionar linhas com condição (IDs pares)
print("-" * 50)
print("Comando usado: df[df['ID'] % 2 == 0]")
print("Selecionando apenas linhas com ID par:")
print(df[df["ID"] % 2 == 0], "\n")

#-------------------------------------------------------
# Alterar o tipo de uma coluna
print("-" * 50)
print("Comando usado: df['ID'] = df['ID'].astype(str)  # comentado")
print(f"Tipo do 'ID' antes: {df['ID'].dtype}")
# df["ID"] = df["ID"].astype(str)
print(f"Tipo do 'ID' depois (sem alteração aplicada): {df['ID'].dtype}\n")

#-------------------------------------------------------
# Alterar valores específicos em uma coluna
df["Nota"] = df["Nota"].replace(6.9, 7.5)
print("-" * 50)
print("Comando usado: df['Nota'] = df['Nota'].replace(6.9, 7.5)")
print("Após substituir a nota 6.9 por 7.5:")
print(df, "\n")

#-------------------------------------------------------
# Adicionar uma nova linha
df.loc[len(df)] = [2, "Eduardo", 25, "Brasília", 5.2]
print("-" * 50)
print("Comando usado: df.loc[len(df)] = [2, 'Eduardo', 25, 'Brasília', 5.2]")
print("Após adicionar uma nova linha para Eduardo:")
print(df, "\n")

#-------------------------------------------------------
# Adicionar uma nova coluna e definir valores com base em condição
df["Status"] = ""
print("-" * 50)
print("Comando usado: df['Status'] = ''")
print("Após adicionar coluna 'Status' vazia:")
print(df, "\n")

df.loc[df["Nota"] >= 7, "Status"] = "Aprovado"
df.loc[df["Nota"] < 7, "Status"] = "Reprovado"
print("-" * 50)
print("Comando usado:")
print("df.loc[df['Nota'] >= 7, 'Status'] = 'Aprovado'")
print("df.loc[df['Nota'] < 7, 'Status'] = 'Reprovado'")
print("Após atualizar a coluna 'Status' com base na nota:")
print(df, "\n")

#-------------------------------------------------------
# Selecionar linhas com ID igual a 2 (int ou string)
print("-" * 50)
print("Comando usado: df[(df['ID'] == 2) | (df['ID'] == '2')]")
print("Selecionando linhas com ID 2 ou '2':")
print(df[(df["ID"] == 2) | (df["ID"] == "2")], "\n")

#-------------------------------------------------------
# Organizar DataFrame por uma coluna
df = df.sort_values("ID")
print("-" * 50)
print("Comando usado: df = df.sort_values('ID')")
print("Após ordenar o DataFrame pela coluna 'ID':")
print(df, "\n")

#-------------------------------------------------------
# Salvar alterações em um novo arquivo Excel
df.to_excel("planilha_pandas_atualizada.xlsx", index=False)
print("-" * 50)
print("Comando usado: df.to_excel('planilha_pandas_atualizada.xlsx', index=False)")
print("Arquivo salvo como 'planilha_pandas_atualizada.xlsx'")
