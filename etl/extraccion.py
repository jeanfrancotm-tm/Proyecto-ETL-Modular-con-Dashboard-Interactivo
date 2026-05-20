import pandas as pd
import logging

#def extraer_datos(csv_path, excel_path):
def extraer_datos(csv_path: str, excel_path: str) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Lee archivos de entrada"""
    try:
        pedidos = pd.read_csv(csv_path, sep="|")
        precios = pd.read_excel(excel_path)

        logging.info(f"Pedidos leídos: {len(pedidos)}")
        logging.info(f"Precios leídos: {len(precios)}")

        return pedidos, precios

    except FileNotFoundError as e:
        logging.error(f"Archivo no encontrado: {e}")
        raise

    except pd.errors.ParserError as e:
        logging.error(f"Error parseando archivo: {e}")
        raise