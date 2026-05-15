import pyclamd

def verificar_arquivo(caminho_arquivo):

    try:

        cd = pyclamd.ClamdNetworkSocket(
            host="clamav",
            port=3310
        )

        resultado = cd.scan_file(caminho_arquivo)

        return resultado

    except Exception as e:

        print(f"Erro ClamAV: {e}")

        return None