from crewai import Crew, Task, Process, Agent, LLM
from crewai.tools import BaseTool
from dotenv import load_dotenv
import os
import shutil

import json
import psycopg2
from google import genai
from google.genai.types import EmbedContentConfig
from crewai.memory import LongTermMemory
from crewai.memory.storage.ltm_sqlite_storage import LTMSQLiteStorage
from crewai.memory.short_term.short_term_memory import ShortTermMemory
from IPython.display import display, Markdown

from pydantic import Field, PrivateAttr
from tools import (
    create_ask_user_input_tool,
    create_profile_fetch_tool,
    create_seasonal_trend_tool,
    create_vector_search_tool,
    create_nl2sql_tool_cart,
    create_nl2sql_tool_orders,
)
from schema import PRODUCT_SCHEMA, CART_SCHEMA, ORDERS_SCHEMA
from agents import (
    create_sales_manager,
    create_clarifier_agent,
    create_profile_fetcher_agent,
    create_seasonal_trend_fetcher_agent,
    create_inventory_agent,
    create_recommendation_manager_agent,
    create_markdown_product_agent,
    create_buying_intent_identifier,
    create_cart_inserter_agent,
    create_customer_support_agent,
    create_order_summary_agent,
)
from tasks import (
    create_clarify_task,
    create_profile_fetch_task,
    create_seasonal_trend_task,
    create_inventory_task,
    create_recommendation_manager_task,
    create_markdown_formatting_task,
    create_identify_product_id_task,
    create_insert_into_cart_task,
    create_customer_support_task,
    create_order_summary_task,
)

load_dotenv()


def main():
    GOOGLE_GEMINI_API = (
        "" if os.getenv("GOOGLE_API_KEY") is None else os.getenv("GOOGLE_API_KEY")
    )
    POSTGRES_URI = (
        "" if os.getenv("POSTGRES_URI_P") is None else os.getenv("POSTGRES_URI_P")
    )

    if not POSTGRES_URI:
        raise ValueError("❌ POSTGRESQL_API_KEY_R not found in .env file")
    LLM_MODEL = os.getenv("GEMINI_LLM_MODEL")
    EMBEDDING_MODEL = os.getenv("GEMINI_EMBEDDING_MODEL")
    llm = LLM(model=LLM_MODEL, api_key=GOOGLE_GEMINI_API)

    # -------------------------------------------------------------------------
    #                         Tools (modularized)
    # -------------------------------------------------------------------------
    ask_user_input_tool = create_ask_user_input_tool()
    profile_fetch_tool = create_profile_fetch_tool()
    seasonal_trend_tool = create_seasonal_trend_tool()
    vector_search_tool = create_vector_search_tool(
        db_uri=POSTGRES_URI,
        gemini_api_key=GOOGLE_GEMINI_API,
    )

    nl2sql_tool_cart = create_nl2sql_tool_cart(POSTGRES_URI)
    nl2sql_tool_order = create_nl2sql_tool_orders(POSTGRES_URI)

    # -------------------------------------------------------------------------
    #                         Agents (modularized)
    # -------------------------------------------------------------------------
    sales_manager = create_sales_manager(llm)
    clarifier_agent = create_clarifier_agent(llm, ask_user_input_tool)
    profile_fetcher_agent = create_profile_fetcher_agent(llm, profile_fetch_tool)
    seasonal_trend_fetcher_agent = create_seasonal_trend_fetcher_agent(
        llm, seasonal_trend_tool
    )
    inventory_agent = create_inventory_agent(llm, vector_search_tool)
    recommendation_manager_agent = create_recommendation_manager_agent(llm)
    markdown_product_agent = create_markdown_product_agent(llm)
    buying_intent_identifier = create_buying_intent_identifier(llm, ask_user_input_tool)
    cart_inserter_agent = create_cart_inserter_agent(llm, nl2sql_tool_cart)
    customer_support_agent = create_customer_support_agent(llm)
    order_summary_agent = create_order_summary_agent(llm, nl2sql_tool_order)

    # -------------------------------------------------------------------------
    #                         Task
    # -------------------------------------------------------------------------
    clarify_task = create_clarify_task(clarifier_agent)

    profile_fetch_task = create_profile_fetch_task(profile_fetcher_agent)

    seasonal_trend_task = create_seasonal_trend_task(seasonal_trend_fetcher_agent)

    inventory_task = create_inventory_task(
        inventory_agent,
        vector_search_tool,
        [profile_fetch_task, seasonal_trend_task, clarify_task],
    )

    recommendation_manager_task = create_recommendation_manager_task(
        recommendation_manager_agent
    )

    markdown_formatting_task = create_markdown_formatting_task(
        markdown_product_agent,
        [inventory_task],
    )

    identify_product_id_task = create_identify_product_id_task(
        buying_intent_identifier,
        [inventory_task, markdown_formatting_task],
    )

    insert_into_cart_task = create_insert_into_cart_task(
        cart_inserter_agent,
        [identify_product_id_task],
        CART_SCHEMA,
    )

    customer_support_task = create_customer_support_task(customer_support_agent)
    order_summary_task = create_order_summary_task(order_summary_agent)

    # -----------------------------------------------------------------------------
    #                               CREW
    # -----------------------------------------------------------------------------

    embedding = {
        "provider": "google-generativeai",
        "config": {
            "api_key": GOOGLE_GEMINI_API,
            "model_name": EMBEDDING_MODEL,
        },
    }

    custom_storage_path = "./storage"
    os.makedirs(custom_storage_path, exist_ok=True)

    crew = Crew(
        agents=[
            sales_manager,
            clarifier_agent,
            recommendation_manager_agent,
            inventory_agent,
            profile_fetcher_agent,
            seasonal_trend_fetcher_agent,
            markdown_product_agent,
            buying_intent_identifier,
            cart_inserter_agent,
            customer_support_agent,
            order_summary_agent,
        ],
        tasks=[
            clarify_task,
            recommendation_manager_task,
            profile_fetch_task,
            seasonal_trend_task,
            inventory_task,
            markdown_formatting_task,
            identify_product_id_task,
            insert_into_cart_task,
            order_summary_task,
            customer_support_task,
        ],
        manager_llm=llm,
        memory=True,
        embedder=embedding,
        long_term_memory=LongTermMemory(
            storage=LTMSQLiteStorage(db_path=f"{custom_storage_path}/memory.db")
        ),
        short_term_memory=ShortTermMemory(embedder_config=embedding),
    )
    while True:
        user_input = input("> ")
        if user_input == "exit":
            break
        result = crew.kickoff(
            inputs={
                "user_input": user_input,
                "product_schema": PRODUCT_SCHEMA,
                "cart_schema": CART_SCHEMA,
                "user_id": "5001",
            }
        )
        print(result)


if __name__ == "__main__":
    main()
