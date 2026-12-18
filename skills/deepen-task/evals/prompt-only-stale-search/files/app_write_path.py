"""How the app updates a product today (API handler)."""


def update_price(pg, product_id, price_cents):
    with pg:
        with pg.cursor() as cur:
            cur.execute("UPDATE products SET price_cents = %s, updated_at = now() WHERE id = %s", (price_cents, product_id))
    # A teammate proposed adding here: es.update(index="products", id=product_id, doc={"price_cents": price_cents})
