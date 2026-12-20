import pandas as pd
dados = pd.read_csv("spacex_launch_dash.csv")
ksc = dados[dados['Launch Site'] == 'KSC LC-39A']
sucesso = (ksc['class'] == 1).sum()
falha = (ksc['class'] == 0).sum()
print("KSC - Sucesso:", sucesso)
print("KSC - Falha:", falha)
