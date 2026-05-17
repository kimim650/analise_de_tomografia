import os
import shutil
import pydicom

# ======================================================
# PASTA PRINCIPAL DOS PACIENTES
# ======================================================

PASTA_PRINCIPAL = r"C:\Users\joaqu\PycharmProjects\PythonProject1\pacientes_estado_avançado"

# ======================================================
# PASTA DE SAÍDA
# ======================================================

PASTA_SAIDA = r"C:\Users\joaqu\PycharmProjects\PythonProject1\exames_dos_pacientes"

# Cria pasta de saída se não existir
os.makedirs(PASTA_SAIDA, exist_ok=True)

# ======================================================
# FUNÇÃO PARA COPIAR EXAMES
# ======================================================

def salvar_exame(caminho_arquivo, nome_paciente):

    try:

        # Cria pasta do paciente
        pasta_paciente = os.path.join(PASTA_SAIDA, nome_paciente)

        os.makedirs(pasta_paciente, exist_ok=True)

        # Nome do arquivo
        nome_arquivo = os.path.basename(caminho_arquivo)

        # Caminho final
        destino = os.path.join(pasta_paciente, nome_arquivo)

        # Copiar arquivo
        shutil.copy2(caminho_arquivo, destino)

        print(f"Salvo: {destino}")

    except Exception as e:
        print(f"Erro ao salvar {caminho_arquivo}")
        print(e)

# ======================================================
# EXPLORAR PASTAS RECURSIVAMENTE
# ======================================================

def explorar_pasta(caminho_pasta, nome_paciente=None):

    try:
        itens = os.listdir(caminho_pasta)

    except Exception as e:
        print(f"Erro ao acessar: {caminho_pasta}")
        print(e)
        return

    pastas = []
    arquivos_dcm = []

    # Separar pastas e arquivos DCM
    for item in itens:

        caminho_completo = os.path.join(caminho_pasta, item)

        if os.path.isdir(caminho_completo):
            pastas.append(caminho_completo)

        elif item.lower().endswith(".dcm"):
            arquivos_dcm.append(caminho_completo)

    # ==================================================
    # SALVAR EXAMES
    # ==================================================

    if arquivos_dcm:

        print(f"\nPaciente: {nome_paciente}")
        print(f"{len(arquivos_dcm)} exame(s) encontrado(s)")

        for arquivo in arquivos_dcm:
            salvar_exame(arquivo, nome_paciente)

    # ==================================================
    # ENTRAR NAS SUBPASTAS
    # ==================================================

    for pasta in pastas:

        nome_pasta = os.path.basename(pasta)

        # Primeira pasta após principal = nome do paciente
        if nome_paciente is None:
            explorar_pasta(pasta, nome_pasta)

        else:
            explorar_pasta(pasta, nome_paciente)

# ======================================================
# INICIAR
# ======================================================

explorar_pasta(PASTA_PRINCIPAL)

print("\nFINALIZADO")