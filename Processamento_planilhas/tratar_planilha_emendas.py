import pandas as pd
import numpy as np

def corrigir_coluna_valor(df, coluna="Valor"):
    df[coluna] = (
        df[coluna]
        .astype(str)
        .str.replace("R$", "", regex=False)
        .str.replace(".", "", regex=False)
        .str.replace(",", ".", regex=False)
        .str.strip()
    )

    df[coluna] = pd.to_numeric(df[coluna], errors="coerce")

    return df


df = pd.read_excel("tabela_orcamento_2026_tratada.xlsx")

pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
pd.set_option('display.max_colwidth', None)

df = df.rename(columns={
    "Valor  Link no valor da célula leva a página com os valores empenhados da emenda  ?": "Valor",
    "GND  Sobre GND ?": "GND",
    "MA  Sobre MA ?": "MA",
    "Fonte  Fonte  ?": "Fonte"
})

corrigir_coluna_valor(df, "Valor")

print(df.columns)