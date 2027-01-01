API_KEY = "AIzaSyFakeSecrsdfsvgetKey12345"

def get_user(conn, user_id):
    query = f"SELECT * FROM users WHERE id = {user_id}"
    return conn.execute(query).fetchall()
