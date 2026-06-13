from database import get_connection


def add_config(key, value, description, visible=1):

    conn = get_connection()

    conn.execute("""
        INSERT OR IGNORE INTO config
        (config_key, config_value, description, visible)
        VALUES (?, ?, ?, ?)
    """, (key, value, description, visible))

    conn.commit()
    conn.close()


def update_config(key, value):

    conn = get_connection()

    conn.execute("""
        UPDATE config
        SET config_value = ?
        WHERE config_key = ?
    """, (value, key))

    conn.commit()
    conn.close()


def get_visible_configs():

    conn = get_connection()

    rows = conn.execute("""
        SELECT *
        FROM config
        WHERE visible = 1
    """).fetchall()

    conn.close()

    return rows


def get_all_configs():

    conn = get_connection()

    rows = conn.execute("""
        SELECT *
        FROM config
    """).fetchall()

    conn.close()

    return rows


def hide_config(key):

    conn = get_connection()

    conn.execute("""
        UPDATE config
        SET visible = 0
        WHERE config_key = ?
    """, (key,))

    conn.commit()
    conn.close()


def show_config(key):

    conn = get_connection()

    conn.execute("""
        UPDATE config
        SET visible = 1
        WHERE config_key = ?
    """, (key,))

    conn.commit()
    conn.close()