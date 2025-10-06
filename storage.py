import json
import os

ARQUIVO = 'aportes.json'

def carregar_aportes():
    if not os.path.exists(ARQUIVO):
        return []
    with open(ARQUIVO, 'r') as f:
        return json.load(f)

def salvar_aportes(aportes):
    with open(ARQUIVO, 'w') as f:
        json.dump(aportes, f, indent=4)
