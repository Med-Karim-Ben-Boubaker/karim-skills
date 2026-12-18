"""Nightly cron (02:00): copy the whole products table from Postgres into Elasticsearch.

Runs ~3 hours for 4.2M rows. Search shows prices and stock up to 24h old.
"""
import psycopg2
from elasticsearch import Elasticsearch, helpers

pg = psycopg2.connect("dbname=shop")
es = Elasticsearch("http://search:9200")


def rows():
    with pg.cursor(name="all_products") as cur:
        cur.execute("SELECT id, name, description, price_cents, stock, updated_at FROM products")
        for id_, name, desc, price, stock, updated in cur:
            yield {"_index": "products", "_id": id_, "_source": {
                "name": name, "description": desc, "price_cents": price, "stock": stock, "updated_at": updated.isoformat()}}


helpers.bulk(es, rows(), chunk_size=2000)
