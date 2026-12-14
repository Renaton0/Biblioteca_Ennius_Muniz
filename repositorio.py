from conexao import conectar


def listar_livros():
    conn = conectar()
    cursor = conn.cursor()
    try:
        sql = (
            "SELECT codigo_geral, isbn, titulo, genero, editora, ano_publicacao "
            "FROM livro ORDER BY codigo_geral DESC"
        )
        cursor.execute(sql)
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()


def buscar_livros(termo):
    conn = conectar()
    cursor = conn.cursor()
    try:
        sql = (
            "SELECT codigo_geral, isbn, titulo, genero, editora, ano_publicacao "
            "FROM livro WHERE titulo LIKE %s ORDER BY titulo ASC"
        )
        cursor.execute(sql, (f"%{termo}%",))
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()


def inserir_livro(isbn, titulo, genero, editora, ano):
    conn = conectar()
    cursor = conn.cursor()
    try:
        sql = (
            "INSERT INTO livro (isbn, titulo, genero, editora, ano_publicacao) "
            "VALUES (%s, %s, %s, %s, %s)"
        )
        cursor.execute(sql, (isbn, titulo, genero, editora, int(ano)))
        conn.commit()
    finally:
        cursor.close()
        conn.close()


def excluir_livro(codigo_geral):
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM livro WHERE codigo_geral = %s", (int(codigo_geral),))
        conn.commit()
    finally:
        cursor.close()
        conn.close()
