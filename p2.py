#Bernardo Rocha Robaina
#202515017
#Turma A de Engenharia de Software


import urllib.request
import urllib.parse
import json
import os
import sys

API_URL = "https://apicadprev.trabalho.gov.br/DAIR_CARTEIRA"
PARAMETROS = {
    "nr_cnpj_entidade": "29.131.075/0001-93",
    "sg_uf": "RJ",
    "dt_ano": "2025"
}
NOME_ARQUIVO_CSV = "investimento_marica_2025.csv"

def extrair_dados():
    print("1. Conectando à API...")

    query_string = urllib.parse.urlencode(PARAMETROS)
    url_completa = API_URL + "?" + query_string

    try:
        with urllib.request.urlopen(url_completa) as resposta:
            conteudo = resposta.read().decode("utf-8")
            resposta_json = json.loads(conteudo)

        dados = resposta_json.get("data", []) 

        print(f"2. API respondeu {len(dados)} registros.")

    except Exception as e:
        print(f"Erro ao acessar API: {e}")
        sys.exit(1)

    if not dados:
        print("\n⚠ Não há dados de investimento para Maricá em 2025.")
        return

    with open(NOME_ARQUIVO_CSV, "w", encoding="utf-8") as f:
        f.write("mes;montante\n")
        for item in dados:
            mes = item.get("dt_mes")
            montante = item.get("vl_carteira")
            f.write(f"{mes};{montante}\n")

    print("\nArquivo CSV gerado com sucesso!")

if __name__ == "__main__":
    extrair_dados()
