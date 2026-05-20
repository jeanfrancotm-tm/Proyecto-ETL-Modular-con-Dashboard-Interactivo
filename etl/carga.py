import sqlite3
import logging

def cargar_sqlite(df, db_path):
    try:
        with sqlite3.connect(db_path) as conn:

            conn.execute("DROP TABLE IF EXISTS pedidos_consolidado")

            conn.execute("""
                CREATE TABLE pedidos_consolidado (
                    Anexo TEXT,
                    Cantidad INTEGER,
                    Codigo_Producto TEXT,
                    Producto TEXT,
                    Categoria TEXT,
                    Fecha TEXT,
                    RUC TEXT,
                    Empresa TEXT,
                    Precio REAL,
                    Costo REAL,
                    Total_Venta REAL,
                    Total_Costo REAL,
                    Margen REAL
                )
            """)

            conn.executemany(
                "INSERT INTO pedidos_consolidado VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                df.values.tolist()
            )

            conn.commit()

            logging.info(f"Registros insertados: {len(df)}")

    except sqlite3.Error as e:
        logging.error(f"Error SQLite: {e}")
        raise