import logging
from config import CSV_PATH, EXCEL_PATH, DB_PATH, LOG_FILE

from etl.extraccion import extraer_datos
from etl.transformacion import transformar_datos
from etl.carga import cargar_sqlite


def setup_logging(log_file):
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)

    # evitar duplicados
    if logger.handlers:
        logger.handlers.clear()

    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    console_handler = logging.StreamHandler()
    file_handler = logging.FileHandler(log_file)

    console_handler.setFormatter(formatter)
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)


def main():
    setup_logging(LOG_FILE)

    logging.info("Inicio ETL")

    try:
        pedidos, precios = extraer_datos(CSV_PATH, EXCEL_PATH)
        df = transformar_datos(pedidos, precios)
        cargar_sqlite(df, DB_PATH)

        logging.info(f"Fin ETL - Registros: {len(df)}")

    except Exception as e:
        logging.error(f"Error en proceso: {e}")


if __name__ == "__main__":
    main()