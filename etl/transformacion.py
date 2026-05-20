import pandas as pd
import logging

logger = logging.getLogger(__name__)

def limpiar_pedidos(df):
    try:
        logger.info(f"Registros iniciales: {len(df)}")

        # Limpiar strings
        for col in df.select_dtypes(include="object").columns:
            df[col] = df[col].str.strip()

        # Categoria
        df["Categoria"] = df["Categoria"].str.title()

        # Eliminar nulos en cantidad
        df = df.dropna(subset=["Cantidad"])

        # Separar Anexo
        df[["RUC", "Empresa"]] = df["Anexo"].str.split(" - ", expand=True)

        # Validar RUC
        df = df[df["RUC"].str.match(r"^\d{11}$", na=False)]

        # Tipos
        df["Cantidad"] = df["Cantidad"].astype(int)

        # Fecha
        df["Fecha"] = pd.to_datetime(df["Fecha"], dayfirst=True, errors="coerce")
        df = df.dropna(subset=["Fecha"])

        logger.info(f"Después de limpieza: {len(df)}")

        return df

    except KeyError as e:
        logging.error(f"Error columnas: {e}")
        raise

    except ValueError as e:
        logging.error(f"Error valores: {e}")
        raise


def consolidar(pedidos, precios):
    try:
        pedidos["Codigo_Producto"] = pedidos["Codigo_Producto"].astype(str).str.strip()
        precios["Codigo_Producto"] = precios["Codigo_Producto"].astype(str).str.strip()

        df = pedidos.merge(precios, on="Codigo_Producto", how="inner")

        logger.info(f"Después del merge: {len(df)}")

        # Validaciones
        df = df[df["Cantidad"] > 0]
        df = df[(df["Precio"] > 0) & (df["Costo"] > 0)]

        # Métricas
        df["Total_Venta"] = df["Cantidad"] * df["Precio"]
        df["Total_Costo"] = df["Cantidad"] * df["Costo"]
        df["Margen"] = df["Total_Venta"] - df["Total_Costo"]

        
        df = df[df["Margen"] >= 0]

        # SQLite
        df["Fecha"] = df["Fecha"].dt.strftime("%Y-%m-%d")

        logger.info(f"Registros finales: {len(df)}")

        columnas = [
            "Anexo","Cantidad","Codigo_Producto","Producto",
            "Categoria","Fecha","RUC","Empresa",
            "Precio","Costo","Total_Venta","Total_Costo","Margen"
        ]

        return df[columnas]

    except KeyError as e:
        logging.error(e)
        raise

    except ValueError as e:
        logging.error(e)
        raise


def transformar_datos(pedidos, precios):
    pedidos = limpiar_pedidos(pedidos)
    return consolidar(pedidos, precios)