import mariadb

def get_connection():
    return mariadb.connect(
        host='localhost',
        user='root',
        password='1611',
        database='gestorContrasenas'
    )
