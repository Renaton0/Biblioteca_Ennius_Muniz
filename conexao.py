import os
import mysql.connector


def carregar_env(caminho=".env"):
    if os.path.exists(caminho):
        with open(caminho, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                linha = linha.strip()
                if linha and not linha.startswith("#") and "=" in linha:
                    chave, valor = linha.split("=", 1)
                    os.environ[chave.strip()] = valor.strip()


def conectar():
    carregar_env()
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", 3307)),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "biblioteca_ennius_muniz"),
    )


if __name__ == "__main__":
    try:
        conn = conectar()
        print("Conexão realizada com sucesso! MySQL:", conn.get_server_info())
        conn.close()
    except mysql.connector.Error as erro:
        print("Falha ao conectar no MySQL (verifique a porta 3307):", erro)
