import pandas as pd

# ======================================================
# 1. Ler os arquivos
# ======================================================

# Instale dependências se necessário:
# pip install pandas xlrd openpyxl

arquivo_diagnostico = "diagnostico.xls"
arquivo_metadata = "metadata.csv"

# Ler arquivos
df_diag = pd.read_excel(arquivo_diagnostico)
df_meta = pd.read_csv(arquivo_metadata)

# ======================================================
# 2. Identificar colunas
# ======================================================

col_paciente = "TCIA Patient ID"

col_diag_paciente = [
    c for c in df_diag.columns
    if "Diagnosis at the Patient Level" in c
][0]

# ======================================================
# 3. Filtrar câncer maligno/metastático
# ======================================================
# 2 = malignant primary lung cancer
# 3 = malignant metastatic disease

filtro_cancer = df_diag[col_diag_paciente].isin([2, 3])

# ======================================================
# 4. Aplicar filtro
# ======================================================

resultado = df_diag[filtro_cancer]

# ======================================================
# 5. Pegar 40 pacientes
# ======================================================

resultado_40 = resultado.head(40)

# ======================================================
# 6. Mostrar resultado
# ======================================================

print("Quantidade encontrada:", len(resultado_40))
print()

colunas_saida = [
    col_paciente,
    col_diag_paciente
]

print(resultado_40[colunas_saida])

# ======================================================
# 7. Salvar CSV
# ======================================================

resultado_40[colunas_saida].to_csv(
    "pacientes_cancer_avancado.csv",
    index=False
)

print()
print("Arquivo salvo: pacientes_cancer_avancado.csv")