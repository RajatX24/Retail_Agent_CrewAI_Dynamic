CART_SCHEMA = """
Table: cart
Columns:
    cartid BIGINT PRIMARY KEY,       -- unique cart entry ID
    productid INTEGER NOT NULL,      -- product added to cart
    userid TEXT NOT NULL,            -- user who owns the cart
    created_at TIMESTAMP,            -- when the cart item was created
    updated_at TIMESTAMP             -- last update time of the cart item
"""
