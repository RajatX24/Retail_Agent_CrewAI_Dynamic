import json
import psycopg2
from pydantic import Field, PrivateAttr
from crewai.tools import BaseTool
from google import genai
from google.genai.types import EmbedContentConfig


class VectorSearchTool(BaseTool):
    name: str = "vector_search"
    description: str = (
        "Semantic product search: take a natural language query, embed it, and find similar products."
    )

    db_uri: str = Field(..., description="Database connection URI")
    gemini_api_key: str = Field(..., description="Google Gemini API key")
    _client: object = PrivateAttr()

    def __init__(self, **data):
        super().__init__(**data)
        self._client = genai.Client(api_key=self.gemini_api_key)

    def get_embedding(self, text: str):
        response = self._client.models.embed_content(
            model="gemini-embedding-001",
            contents=[text],
            config=EmbedContentConfig(output_dimensionality=1536),
        )
        return response.embeddings[0].values

    def _run(self, query: str, limit: int = 5) -> str:
        try:
            query_vec = self.get_embedding(query)
            conn = psycopg2.connect(self.db_uri)
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT id, name, category, color, size, material, brand, price, stock, "imageURL"
                FROM products
                ORDER BY embedding <=> %s::vector
                LIMIT %s;
                """,
                (query_vec, limit),
            )
            rows = cursor.fetchall()
            cursor.close()
            conn.close()
            results = [
                {
                    "id": r[0],
                    "name": r[1],
                    "category": r[2],
                    "color": r[3],
                    "size": r[4],
                    "material": r[5],
                    "brand": r[6],
                    "price": float(r[7]),
                    "stock": r[8],
                    "imageURL": r[9],
                }
                for r in rows
            ]
            return json.dumps(results)
        except Exception as e:
            return json.dumps({"error": str(e)})


def create_vector_search_tool(db_uri: str, gemini_api_key: str) -> VectorSearchTool:
    return VectorSearchTool(db_uri=db_uri, gemini_api_key=gemini_api_key)
