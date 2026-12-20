"""Ensure target MySQL/TiDB database exists before running Alembic migrations."""

import os

import certifi
import pymysql


def main():
    if os.environ.get("SKIP_DB_CREATE", "").lower() in ("1", "true", "yes"):
        return

    host = os.environ.get("MYSQL_HOST", "localhost")
    port = int(os.environ.get("MYSQL_PORT", "3306"))
    user = os.environ.get("MYSQL_USER", "root")
    password = os.environ.get("MYSQL_PASSWORD", "")
    db_name = os.environ.get("MYSQL_DB", "workbridge")

    kwargs = {
        "host": host,
        "port": port,
        "user": user,
        "password": password,
        "connect_timeout": 15,
    }
    if os.environ.get("MYSQL_SSL", "").lower() in ("1", "true", "yes"):
        ssl_ca = os.environ.get("MYSQL_SSL_CA") or certifi.where()
        kwargs["ssl"] = {"ca": ssl_ca}

    try:
        conn = pymysql.connect(**kwargs)
        try:
            with conn.cursor() as cur:
                safe_db = db_name.replace("`", "")
                cur.execute(f"CREATE DATABASE IF NOT EXISTS `{safe_db}`")
            conn.commit()
        finally:
            conn.close()
    except pymysql.MySQLError as exc:
        print(f"ensure_db skipped or handled: {exc}")


if __name__ == "__main__":
    main()
