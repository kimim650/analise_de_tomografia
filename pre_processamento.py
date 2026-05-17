import os
import cv2
import numpy as np
import pydicom

# ======================================================
# PASTA PRINCIPAL
# ======================================================

PASTA_PRINCIPAL = r"C:\Users\joaqu\PycharmProjects\PythonProject1\exames_dos_pacientes"

# ======================================================
# PASTA PARA SALVAR
# ======================================================

PASTA_SAIDA = r"C:\Users\joaqu\PycharmProjects\PythonProject1\preprocessados"

# ======================================================
# PRÉ-PROCESSAMENTO DO ARTIGO
# ======================================================

def preprocessamento_artigo(imagem):

    # NORMALIZAÇÃO
    imagem = imagem.astype(np.float32)

    imagem = (
        imagem - np.min(imagem)
    ) / (
        np.max(imagem) - np.min(imagem)
    )

    imagem = (imagem * 255).astype(np.uint8)

    # RESIZE 64x64
    imagem = cv2.resize(imagem, (64, 64))

    # GAUSSIAN BLUR
    blur = cv2.GaussianBlur(
        imagem,
        (5, 5),
        0
    )

    # OTSU THRESHOLD
    _, mascara = cv2.threshold(
        blur,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )

    # MORFOLOGIA
    kernel = np.ones((3, 3), np.uint8)

    mascara = cv2.morphologyEx(
        mascara,
        cv2.MORPH_OPEN,
        kernel
    )

    mascara = cv2.morphologyEx(
        mascara,
        cv2.MORPH_CLOSE,
        kernel
    )

    # APLICAR MÁSCARA
    imagem_final = cv2.bitwise_and(
        imagem,
        imagem,
        mask=mascara
    )

    return imagem_final

# ======================================================
# SALVAR IMAGEM
# ======================================================

def salvar_imagem(imagem, caminho_saida):

    cv2.imwrite(caminho_saida, imagem)

# ======================================================
# PROCESSAR DICOM
# ======================================================

def processar_dicom(caminho_arquivo, pasta_relativa):

    try:

        print("\nLENDO:")
        print(caminho_arquivo)

        ds = pydicom.dcmread(caminho_arquivo)

        imagem = ds.pixel_array

        imagem_preprocessada = preprocessamento_artigo(imagem)

        # ==================================================
        # CRIAR PASTA DO PACIENTE
        # ==================================================

        pasta_destino = os.path.join(
            PASTA_SAIDA,
            pasta_relativa
        )

        os.makedirs(pasta_destino, exist_ok=True)

        # ==================================================
        # NOME DO ARQUIVO
        # ==================================================

        nome_arquivo = os.path.splitext(
            os.path.basename(caminho_arquivo)
        )[0]

        caminho_saida = os.path.join(
            pasta_destino,
            nome_arquivo + ".png"
        )

        # ==================================================
        # SALVAR
        # ==================================================

        salvar_imagem(
            imagem_preprocessada,
            caminho_saida
        )

        print("SALVO:")
        print(caminho_saida)

    except Exception as e:

        print("\nERRO:")
        print(caminho_arquivo)
        print(e)

# ======================================================
# EXPLORAR PASTAS
# ======================================================

def explorar_pasta(pasta_atual, pasta_relativa=""):

    try:

        itens = os.listdir(pasta_atual)

    except Exception as e:

        print("ERRO AO LER:")
        print(pasta_atual)
        print(e)
        return

    # ==================================================
    # ENTRAR NAS SUBPASTAS
    # ==================================================

    for item in itens:

        caminho_completo = os.path.join(
            pasta_atual,
            item
        )

        if os.path.isdir(caminho_completo):

            nova_relativa = os.path.join(
                pasta_relativa,
                item
            )

            explorar_pasta(
                caminho_completo,
                nova_relativa
            )

    # ==================================================
    # PROCESSAR DCM
    # ==================================================

    for item in itens:

        caminho_completo = os.path.join(
            pasta_atual,
            item
        )

        if item.lower().endswith(".dcm"):

            processar_dicom(
                caminho_completo,
                pasta_relativa
            )

# ======================================================
# INICIAR
# ======================================================

print("\nINICIANDO...\n")

os.makedirs(PASTA_SAIDA, exist_ok=True)

explorar_pasta(PASTA_PRINCIPAL)

print("\nFINALIZADO.")