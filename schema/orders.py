ORDERS_SCHEMA = """
Table: orders
Columns:
    id INTEGER PRIMARY KEY,          -- unique order ID
    productid INTEGER,               -- product being ordered
    userid INTEGER,                  -- customer placing the order
    status TEXT DEFAULT 'pending'    -- Delivered, pending, confirmed, shipped, cancelled
"""
