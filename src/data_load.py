import pandas as pd
from sqlalchemy import URL, create_engine

from src.config import DBConfig

def load_user_product_rating(limit: int | None = None) -> pd.DataFrame:
    cfg = DBConfig()
    url = URL.create("mysql+pymysql", username=cfg.user, password=cfg.password, host=cfg.host, port=cfg.port, database=cfg.database)
    engine = create_engine(url)

    q = "SELECT * FROM user_product_rating"
    if limit is not None:
        q += f" LIMIT {int(limit)}"

    try:
        return pd.read_sql(q, engine)
    finally:
        engine.dispose()


def load_order_item_review_ml(limit: int | None = None) -> pd.DataFrame:
    cfg = DBConfig()
    url = URL.create("mysql+pymysql", username=cfg.user, password=cfg.password, host=cfg.host, port=cfg.port, database=cfg.database)
    engine = create_engine(url)

    q = "SELECT * FROM order_item_review_ml"
    if limit is not None:
        q += f" LIMIT {int(limit)}"

    try:
        return pd.read_sql(q, engine)
    finally:
        engine.dispose()