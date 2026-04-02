import pandas as pd
import numpy as np

class DataFrame:
    def __init__(self) -> None:
        pass

    def geral(self):
        NomeDoArquivo = "BASE_PRINCIPAL.xlsx"
        NomeDaAba = "BASE_PRINCIPAL"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:48]
        DF = DF.values.tolist()

        return DF

    def base_OP(self):
        NomeDoArquivo = "BASE_PRINCIPAL.xlsx"
        NomeDaAba = "BASE_PRINCIPAL"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF = DF.fillna('-')
        DF['NR_PROCESSO'] = DF['NR_PROCESSO'].astype(str)
        DF = DF.iloc[:,0:48]
        DF = DF.values.tolist()

        return DF

    def base_prestacao(self):
        NomeDoArquivo = "BASE_PRINCIPAL.xlsx"
        NomeDaAba = "BASE_PRINCIPAL"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:48]
        DF = DF.values.tolist()

        return DF

    def base_analise(self):
        NomeDoArquivo = "BASE_PRINCIPAL.xlsx"
        NomeDaAba = "BASE_PRINCIPAL"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:48]
        DF = DF.values.tolist()

        return DF

    def saldo_empenhos_analise(self):
        NomeDoArquivo = "EMPENHOS_SALDOS.xlsx"
        NomeDaAba = "Saldo - R$ (Conta Contábil)"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:23]
        DF = DF.values.tolist()

        return DF

    def saldo_empenhos_monitoramento(self):
        NomeDoArquivo = "EMPENHOS_SALDOS.xlsx"
        NomeDaAba = "Saldo - R$ (Conta Contábil)"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:23]
        DF = DF.values.tolist()

        return DF

    def base_acompanhamento(self):
        NomeDoArquivo = "ACOMPANHAMENTO.xlsx"
        NomeDaAba = "ACOMPANHAMENTO"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:7]
        DF = DF.values.tolist()

        return DF

    def base_monitoramento_pagamento(self):
        NomeDoArquivo = "BASE_PRINCIPAL.xlsx"
        NomeDaAba = "BASE_PRINCIPAL"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:45]
        DF = DF.values.tolist()

        return DF

    def base_entidade(self):
        NomeDoArquivo = "entidades.xlsx"
        NomeDaAba = "siconv_convenio"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:3]
        DF = DF.values.tolist()

        return DF

    def base_plano(self):
        NomeDoArquivo = "PLANO_TRABALHO.xlsx"
        NomeDaAba = "Plan1"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:2]
        DF = DF.values.tolist()

        return DF

    def base_contratos(self):
        NomeDoArquivo = "BASE_PRINCIPAL.xlsx"
        NomeDaAba = "BASE_PRINCIPAL"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:45]
        DF = DF[(DF['BASE DISTRIBUIÇÃO'] == 'BASE CONTRATOS') & (DF['ANO_PROP'] >= 2018)]
        DF = DF.values.tolist()

        return DF

    def base_setor_A(self):
        NomeDoArquivo = "BASE_PRINCIPAL.xlsx"
        NomeDaAba = "BASE_PRINCIPAL"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:42]
        DF = DF[(DF['BASE DISTRIBUIÇÃO'] == 'BASE SETOR A')]
        DF = DF.values.tolist()

        return DF

    def base_setor_B(self):
        NomeDoArquivo = "BASE_PRINCIPAL.xlsx"
        NomeDaAba = "BASE_PRINCIPAL"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:48]
        DF = DF[
            (DF['BASE DISTRIBUIÇÃO'] == 'BASE SETOR B') |
            (DF['BASE DISTRIBUIÇÃO'] == 'BASE SETOR B BANCADA') |
            (DF['BASE DISTRIBUIÇÃO'] == 'BASE SETOR B CONTRATOS')
        ]
        DF = DF.values.tolist()

        return DF

    def base_formalizacao(self):
        NomeDoArquivo = "BASE_PRINCIPAL.xlsx"
        NomeDaAba = "BASE_PRINCIPAL"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:42]
        DF = DF[
            (DF['BASE DISTRIBUIÇÃO'] == 'BASE SETOR B') |
            (DF['BASE DISTRIBUIÇÃO'] == 'BASE SETOR B BANCADA') |
            (DF['BASE DISTRIBUIÇÃO'] == 'BASE SETOR B CONTRATOS')
        ]
        DF = DF.values.tolist()

        return DF

    def base_setor_B_pagamento(self):
        NomeDoArquivo = "BASE_PRINCIPAL.xlsx"
        NomeDaAba = "BASE_PRINCIPAL"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:42]
        DF = DF[
            (DF['BASE DISTRIBUIÇÃO'] == 'BASE SETOR B') |
            (DF['BASE DISTRIBUIÇÃO'] == 'BASE SETOR B BANCADA') |
            (DF['BASE DISTRIBUIÇÃO'] == 'BASE SETOR B CONTRATOS')
        ]
        DF = DF.values.tolist()

        return DF

    def base_setor_C(self):
        NomeDoArquivo = "BASE_PRINCIPAL.xlsx"
        NomeDaAba = "BASE_PRINCIPAL"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:48]
        DF = DF[
            (DF['BASE DISTRIBUIÇÃO'] == 'BASE SETOR C') |
            (DF['BASE DISTRIBUIÇÃO'] == 'BASE SETOR C CONTRATOS')
        ]
        DF = DF.values.tolist()

        return DF

    def base_historico(self):
        NomeDoArquivo = "base_historico.xlsb"
        NomeDaAba = "Base_historico"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        BS_A = DF[(DF['SIT_PROPOSTA'] == 'Proposta/Plano de Trabalho Aprovados') & (DF['ANO_PROP'].isin([2023, 2021, 2025]))].copy()
        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        BS_B = DF[DF['ANO_PROP'].isin([2021, 2024, 2025, 2026])].copy()
        DF = pd.concat([BS_A, BS_B], ignore_index=True)
        DF = DF.iloc[:,0:42].fillna('-')
        DF = DF.values.tolist()

        return DF

    def base_periodo(self):
        NomeDoArquivo = "base_historico.xlsb"
        NomeDaAba = "Base_historico"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        programas = [
            1000010240001, 1000010240002, 1000010240003, 1000010240004,
            1000010240005, 1000010240006, 1000010240007, 1000010240008,
            1000010240009, 1000010240010, 1000010240011, 1000010240012,
            1000010240013, 1000010240014, 1000010240015, 1000010240016,
            1000010240017, 1000010240018, 1000010240019, 1000010240020
        ]
        BS_periodo = DF[(DF['ANO_PROP'] == 2024) & (DF['COD_PROGRAMA'].isin(programas))]
        DF = BS_periodo
        DF = DF.iloc[:,0:42].fillna('-')
        DF = DF.values.tolist()

        return DF

    def pagamento(self):
        NomeDoArquivo = "PAGAMENTOS.xlsx"
        NomeDaAba = "Pagamento"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF[DF.columns[5]] = DF[DF.columns[5]].dt.strftime("%d/%m/%Y %H:%M")
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:6]
        DF = DF.values.tolist()

        return DF

    def pagamento_geral(self):
        NomeDoArquivo = "PAGAMENTOS.xlsx"
        NomeDaAba = "MOVIMENTAÇÃO FINANCEIRA"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF[DF.columns[4]] = DF[DF.columns[4]].dt.strftime("%d/%m/%Y")
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:9]
        DF = DF[
            (DF['BASE DE DADOS'] != 'BASE PRESTAÇÃO') &
            (DF['BASE DE DADOS'] != 'BASE SETOR A') &
            (DF['BASE DE DADOS'] != 'BASE FINANCEIRO')
        ]
        DF = DF.values.tolist()

        return DF

    def bloqueio_prazo(self):
        NomeDoArquivo = "Bloqueios_prazo.xlsx"
        NomeDaAba = "BLOQUEIOS"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:6]
        DF = DF.values.tolist()

        return DF

    def licit_elaboracao(self):
        NomeDoArquivo = "LICITACAO_BASE.xlsx"
        NomeDaAba = "Base_licitacao_em_elaboracao"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF[DF.columns[4]] = DF[DF.columns[4]].dt.strftime("%d/%m/%Y")
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:8]
        DF = DF.values.tolist()

        return DF

    def licit_aguardando(self):
        NomeDoArquivo = "LICITACAO_BASE.xlsx"
        NomeDaAba = "AGUARDANDO ACEITE"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF[DF.columns[3]] = DF[DF.columns[3]].dt.strftime("%d/%m/%Y")
        DF = DF.fillna('')
        DF[DF.columns[0]] = DF[DF.columns[0]].apply(lambda x: int(x) if x != '' else x)
        DF = DF.iloc[:,0:9]
        DF = DF.values.tolist()

        return DF

    def licit_aceita(self):
        NomeDoArquivo = "LICITACAO_BASE.xlsx"
        NomeDaAba = "Base_licitacao_aceites"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF[DF.columns[3]] = DF[DF.columns[3]].dt.strftime('%d/%m/%Y')
        DF[DF.columns[2]] = DF[DF.columns[2]].dt.strftime('%d/%m/%Y')
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:8]
        DF = DF.values.tolist()

        return DF

    def desembolso(self):
        NomeDoArquivo = "desembolso.xlsb"
        NomeDaAba = "base_desembolso"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:13]
        DF = DF.values.tolist()

        return DF

    def cronograma(self):
        NomeDoArquivo = "desembolso.xlsb"
        NomeDaAba = "CRONO"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:6]
        DF = DF.values.tolist()

        return DF

    def pad(self):
        NomeDoArquivo = "PAD_SETOR.xlsx"
        NomeDaAba = "PAD SETOR"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF[DF.columns[8]] = DF[DF.columns[8]]
        DF = DF.fillna('-')
        def converter(value):
            if value != '-':
                return float(value)
            else:
                return value
        DF = DF.iloc[:,0:9]
        DF = DF.values.tolist()

        return DF

    def contar(self):
        NomeDoArquivo = "LICITACAO_BASE.xlsx"
        NomeDaAba = "Base_licitacao_em_elaboracao"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        qtd = DF[DF.columns[0]].count()

        return qtd

    def pagamentos_contratos(self):
        NomeDoArquivo = "PAGAMENTOS.xlsx"
        NomeDaAba = "MOVIMENTAÇÃO FINANCEIRA"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF[DF.columns[4]] = DF[DF.columns[4]].dt.strftime("%d/%m/%Y")
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:9]
        DF = DF.values.tolist()

        return DF

    def pagamento_tributo(self):
        NomeDoArquivo = "PAGAMENTOS.xlsx"
        NomeDaAba = "pagamento_tributo"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF[DF.columns[1]] = DF[DF.columns[1]].dt.strftime("%d/%m/%Y")
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:4]
        DF = DF.values.tolist()

        return DF

    def dados_prestacao_contas(self):
        NomeDoArquivo = "DADOS_PC.xlsx"
        NomeDaAba = "DADOS_PC"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:32]
        DF = DF.values.tolist()

        return DF

    def dados_financeiro(self):
        NomeDoArquivo = "Dados_Financeiro.xlsx"
        NomeDaAba = "Dinamica"
        caminho = f"..\\FINANCEIRO\\SITUAÇÃO FINANCEIRA\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:5]
        DF = DF.values.tolist()

        return DF

    def saldo(self):
        NomeDoArquivo = "SALDO_CONTA.xlsx"
        NomeDaAba = "SALDO"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:5]
        DF = DF.values.tolist()

        return DF

    def rendimento(self):
        NomeDoArquivo = "RENDIMENTO_APLICACAO.xlsx"
        NomeDaAba = "Rendimento de Aplicacao"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:5]
        DF = DF.values.tolist()

        return DF

    def ta_pt(self):
        NomeDoArquivo = "TA_PT.xlsx"
        NomeDaAba = "TA_PT"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:5]
        DF = DF.values.tolist()

        return DF

    def controle_financeiro(self):
        NomeDoArquivo = "Controle_Financeiro.xlsb"
        NomeDaAba = "Controle"
        caminho = f"..\\FINANCEIRO\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba, header=1)
        DF = DF.fillna('-')
        DF = DF.iloc[:,1:26]
        DF = DF.values.tolist()

        return DF

    def apoiador(self):
        NomeDoArquivo = "base_historico.xlsb"
        NomeDaAba = "apoiadores"
        caminho = f"..\\{NomeDoArquivo}"

        DF = pd.read_excel(caminho, sheet_name=NomeDaAba)
        DF = DF.fillna('-')
        DF = DF.iloc[:,0:6]
        DF = DF.values.tolist()

        return DF

    def base_formatado(self):
        NomeDoArquivo = "base_historico.xlsb"
        NomeDaAba = "Base_historico"
        caminho = f"..\\{NomeDoArquivo}"

        # 1. Carrega o Excel
        df = pd.read_excel(caminho, sheet_name=NomeDaAba)

        programas = [1000010250001]
        df = df[(df['COD_PROGRAMA'].isin(programas))]
        df = df.iloc[:,0:42].fillna('-')

        # 2. Índices das colunas de data: F(5), M(12), N(13), AO(40), AP(41)
        colunas_datas_indices = [5, 12, 13, 40, 41]

        # 3. Itera e converte considerando o formato numérico do Excel
        for col_idx in colunas_datas_indices:
            if col_idx < len(df.columns):
                nome_coluna = df.columns[col_idx]

                # TENTATIVA 1: Converte assumindo que é número serial do Excel (Dias desde 1899)
                # Isso corrige o problema de "1970"
                datas_convertidas = pd.to_datetime(
                    df[nome_coluna],
                    unit='D',
                    origin='1899-12-30',
                    errors='coerce'
                )

                # TENTATIVA 2: Caso não sejam números (ex: já sejam texto "25/12/2023"),
                # o passo acima gera 'NaT'. Então tentamos a conversão padrão para preencher as falhas.
                mask_nat = datas_convertidas.isna()
                if mask_nat.any():
                    datas_convertidas[mask_nat] = pd.to_datetime(
                        df.loc[mask_nat, nome_coluna],
                        errors='coerce'
                    )

                # Formata para DD/MM/YYYY
                df[nome_coluna] = datas_convertidas.dt.strftime('%d/%m/%Y')

        # 4. Limpeza final (NaN vira vazio) e conversão para envio
        df = df.fillna('')
        df = df.astype(str)
        df = df.iloc[:,0:42]

        return df.values.tolist()


# classe = DataFrame()
# print(classe.saldo_empenhos_analise())