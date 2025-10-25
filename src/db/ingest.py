import pandas as pd

def import_planilha(db, caminho_planilha):
    df = pd.read_excel(caminho_planilha)
    inseridos, ignorados = 0, 0
    for _, row in df.iterrows():
        data = {
            "nome": row["Nome"],
            "cargo": row["Cargo"],
            "departamento": row["Departamento"],
            "observacoes": row["Observacoes"],
            "telefone": row["Telefone"],
            "email": row["Email"],
            "cpf": row["CPF"]
        }
        if db.insert_funcionario(data):
            inseridos += 1
        else:
            ignorados += 1
    return inseridos, ignorados
