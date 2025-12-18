from crewai_tools import NL2SQLTool


def create_nl2sql_tool(db_uri: str, tables, columns) -> NL2SQLTool:
    return NL2SQLTool(db_uri=db_uri, tables=tables, columns=columns)


def create_nl2sql_tool_cart(db_uri: str) -> NL2SQLTool:
    return NL2SQLTool(
        db_uri=db_uri,
        tables=["carts"],
        columns={
            "carts": {
                "productid": "INTEGER",
                "userid": "TEXT",
            }
        },
    )


def create_nl2sql_tool_orders(db_uri: str) -> NL2SQLTool:
    return NL2SQLTool(
        db_uri=db_uri,
        tables=["orders"],
        columns={
            "orders": {
                "id": "INTEGER PRIMARY KEY",
                "productid": "INTEGER",
                "userid": "INTEGER",
                "status": "TEXT CHECK (status IN ('pending', 'confirmed', 'shipped', 'delivered', 'cancelled'))",
            }
        },
    )
