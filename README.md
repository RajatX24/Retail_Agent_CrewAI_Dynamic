# 🛍️ Retail Agent - Agentic AI for Conversational Omnichannel Commerce
<img width="1920" height="1080" alt="Retail Agent" src="https://github.com/user-attachments/assets/fd534426-d58c-4737-9e47-7c49520f62a4" />

[![Python Version](https://img.shields.io/badge/python-3.13%2B-blue.svg)](https://www.python.org/downloads/)
[![CrewAI](https://img.shields.io/badge/CrewAI-1.7.1%2B-orange.svg)](https://github.com/joaomdmoura/crewAI)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

An intelligent, multi-agent retail shopping assistant powered by CrewAI and Google Gemini that provides personalized product recommendations, manages shopping carts, and handles customer support queries through natural language conversations.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [System Flow](#system-flow)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Agents & Tasks](#agents--tasks)
- [Tools](#tools)
- [Database Schema](#database-schema)
- [Technologies Used](#technologies-used)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

The Retail Agent is an advanced conversational AI system designed to revolutionize the online shopping experience. Built using CrewAI's multi-agent orchestration framework and powered by Google Gemini's LLM capabilities, this system simulates a complete retail assistant team that collaborates to provide intelligent, context-aware shopping assistance.

### Key Capabilities

- **🧠 Intelligent Query Understanding**: Automatically detects missing information and asks clarifying questions
- **👤 User Profile Integration**: Leverages stored user preferences for personalized recommendations
- **🌤️ Seasonal Awareness**: Incorporates current fashion trends and seasonal categories
- **🔍 Semantic Product Search**: Uses vector embeddings for context-aware product discovery
- **🛒 Cart Management**: Seamlessly adds products to cart with natural language commands
- **📦 Order Tracking**: Provides comprehensive order history and status updates
- **💬 Natural Conversation**: Maintains context across multiple interactions using long-term and short-term memory

## ✨ Features

### 🛍️ Shopping Experience

- Natural language product search with semantic understanding
- Personalized recommendations based on user preferences
- Seasonal trend integration for relevant suggestions
- Beautiful Markdown-formatted product catalogs
- Real-time inventory lookup with vector similarity search

### 🤖 Multi-Agent Collaboration

- **Sales Manager**: Orchestrates the entire shopping workflow
- **Query Refiner**: Identifies and fills information gaps
- **Profile Fetcher**: Retrieves user preferences and shopping history
- **Seasonal Trend Analyzer**: Provides contextual fashion insights
- **Inventory Specialist**: Performs semantic product searches
- **Recommendation Manager**: Ranks and prioritizes product suggestions
- **Markdown Formatter**: Creates elegant product presentations
- **Buying Intent Identifier**: Detects purchase signals and retrieves product IDs
- **Cart Manager**: Handles cart operations with database integration
- **Customer Support**: Manages order inquiries and status updates
- **Order Summary Agent**: Aggregates and summarizes order history

### 🧠 Memory & Context Management

- **Long-term Memory**: Persistent storage of user interactions and preferences
- **Short-term Memory**: Session-based context for coherent conversations
- **Embeddings-based Recall**: Semantic search through conversation history

## 🏗️ Architecture

![Architecture Diagram](assets/architecture%20diagram/architecture.png)

## 🔄 System Flow

![Flowchart](assets/flowchart/flowchart.png)

### 1️⃣ Query Processing

```
User Input → Sales Manager → Query Classification
                    ├─→ Order/Support Query → Customer Support Flow
                    └─→ Shopping Query → Sales Flow
```

### 2️⃣ Sales Flow

```
Query Refiner (clarify missing details)
    ↓
Profile Fetcher (user preferences) ──┐
Seasonal Trend (fashion insights) ───┼─→ Enriched Query
User's Refined Query ────────────────┘
    ↓
Inventory Agent (vector similarity search)
    ↓
Recommendation Manager (ranking & filtering)
    ↓
Markdown Formatter (beautiful catalog)
    ↓
Display to User
```

### 3️⃣ Buying Intent Flow

```
User expresses buying intent
    ↓
Buying Intent Identifier (ask product name)
    ↓
Search Crew Memory (retrieve product ID)
    ↓
Cart Inserter (SQL INSERT into CART table)
    ↓
Confirmation Message
```

### 4️⃣ Support Flow

```
User asks about orders
    ↓
Customer Support Agent
    ↓
Order Summary Agent (fetch from DB)
    ↓
Summarize: count, statuses, totals
    ↓
Friendly explanation to user
```

## 📁 Project Structure

```
RETAIL_AGENT/
├── agents/                      # Agent definitions (modular)
│   ├── __init__.py              # Agent factory exports
│   ├── sales_manager.py         # Sales orchestrator
│   ├── clarifier.py             # Query refiner
│   ├── profile_fetcher.py       # User preference retriever
│   ├── seasonal_trend_fetcher.py # Trend analyzer
│   ├── inventory.py             # Product search specialist
│   ├── recommendation_manager.py # Recommendation orchestrator
│   ├── markdown_product.py      # Product formatter
│   ├── buying_intent_identifier.py # Purchase intent detector
│   ├── cart_inserter.py         # Cart operations handler
│   ├── customer_support.py      # Support agent
│   └── order_summary.py         # Order aggregator
│
├── tasks/                       # Task definitions (modular)
│   ├── __init__.py              # Task factory exports
│   ├── clarify.py               # Clarification task
│   ├── profile_fetch.py         # Profile retrieval task
│   ├── seasonal_trend.py        # Trend fetching task
│   ├── inventory.py             # Inventory search task
│   ├── recommendation_manager.py # Recommendation task
│   ├── markdown_formatting.py   # Formatting task
│   ├── identify_product_id.py   # Product ID lookup task
│   ├── insert_into_cart.py      # Cart insertion task
│   ├── customer_support.py      # Support task
│   └── order_summary.py         # Order summary task
│
├── tools/                       # Custom tools (modular)
│   ├── __init__.py              # Tool factory exports
│   ├── ask_user_input.py        # Interactive input tool
│   ├── profile_fetch.py         # Profile retrieval tool
│   ├── seasonal_trend.py        # Seasonal data tool
│   ├── vector_search.py         # Semantic search tool
│   └── nl2sql.py                # NL2SQL tool factories
│
├── schema/                      # Database schemas
│   ├── __init__.py              # Schema exports
│   ├── products.py              # Product table schema
│   ├── cart.py                  # Cart table schema
│   └── orders.py                # Orders table schema
│
├── storage/                     # Memory storage (auto-generated)
│   └── memory.db                # SQLite for long-term memory
│
├── rajatshukla1000_submission/  # Project documentation
│   ├── architecture diagram/    # System architecture visuals
│   ├── flowchart/               # Process flow diagrams
│   ├── presentation/            # Project presentation
│   ├── video_demo/              # Demo videos
│   └── wireframes/              # UI wireframes (desktop & mobile)
│
├── main.py                      # Application entry point
├── pyproject.toml               # Project dependencies
├── sample.env                   # Environment variables template
└── README.md                    # This file
```

## 🚀 Installation

### Prerequisites

- Python 3.13 or higher
- PostgreSQL database with pgvector extension
- Google Gemini API key
- uv package manager (recommended) or pip

### Step 1: Clone the Repository

```bash
git clone https://github.com/RajatX24/Retail_Agent_CrewAI_Dynamic.git
cd RETAIL_AGENT
```

### Step 2: Create Virtual Environment

#### Using uv (Recommended)

```bash
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

#### Using pip

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

### Step 3: Install Dependencies

#### Using uv

```bash
uv pip install -r pyproject.toml
```

#### Using pip

```bash
pip install crewai[google-genai,tools]>=1.7.1
pip install google-generativeai>=0.8.5
pip install ipython>=9.8.0
pip install psycopg2>=2.9.11
pip install pydantic>=2.11.10
```

### Step 4: Set Up PostgreSQL Database

1. Install PostgreSQL and pgvector extension:

```sql
CREATE EXTENSION vector;
```

2. Create tables:

```sql
-- Products table with vector embeddings
CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    category TEXT,
    color TEXT,
    size TEXT,
    material TEXT,
    brand TEXT,
    price NUMERIC(10, 2),
    stock INTEGER,
    "imageURL" TEXT,
    embedding VECTOR(1536)  -- For semantic search
);

-- Cart table
CREATE TABLE carts (
    cartid BIGSERIAL PRIMARY KEY,
    productid INTEGER NOT NULL,
    userid TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Orders table
CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    productid INTEGER,
    userid INTEGER,
    status TEXT DEFAULT 'pending'
        CHECK (status IN ('pending', 'confirmed', 'shipped', 'delivered', 'cancelled'))
);
```

3. Create vector index for fast similarity search:

```sql
CREATE INDEX ON products USING ivfflat (embedding vector_cosine_ops);
```

### Step 5: Configure Environment Variables

Create a `.env` file from the sample:

```bash
cp sample.env .env
```

Edit `.env` with your credentials:

```env
GOOGLE_API_KEY=your_google_gemini_api_key_here
POSTGRES_URI_P=postgresql://user:password@host:port/database
GEMINI_LLM_MODEL=google/gemini-2.5-pro
GEMINI_EMBEDDING_MODEL=gemini-embedding-001
```

## ⚙️ Configuration

### Environment Variables

| Variable                 | Description                                  | Example                                        |
| ------------------------ | -------------------------------------------- | ---------------------------------------------- |
| `GOOGLE_API_KEY`         | Google Gemini API key for LLM and embeddings | `AIzaSy...`                                    |
| `POSTGRES_URI_P`         | PostgreSQL connection string                 | `postgresql://user:pass@localhost:5432/retail` |
| `GEMINI_LLM_MODEL`       | Gemini model for agents                      | `google/gemini-2.5-pro`                        |
| `GEMINI_EMBEDDING_MODEL` | Embedding model for vector search            | `gemini-embedding-001`                         |

### Memory Configuration

The system uses dual memory layers:

- **Long-term Memory**: Stored in `./storage/memory.db` (SQLite)
- **Short-term Memory**: In-memory session context
- **Embeddings**: Google Gemini embeddings for semantic recall

Memory is automatically cleared on each run for fresh sessions.

## 💻 Usage

### Starting the Agent

```bash
python main.py
```

You'll see a prompt:

```
>
```

### Example Interactions

#### 1️⃣ Product Discovery

```
> I need a blazer for winter

🤔 What size do you prefer?
💬 Your answer: M

🤔 What's your budget range?
💬 Your answer: 2000-3000

📂 Fetching user profile data...
✅ User profile retrieved.

🍁 Fetching seasonal trends...
✅ Seasonal trends retrieved.

[Agent searches inventory and returns:]

## Product Recommendations

### 1. Allen Solly Formal Blazer
- **Category**: Blazer
- **Color**: Navy Blue
- **Size**: M
- **Material**: Wool Blend
- **Brand**: Allen Solly
- **Price**: ₹2,499
- **Stock**: 15 units
- ![Product](https://example.com/blazer.jpg)

[... more products ...]
```

#### 2️⃣ Adding to Cart

```
> I want to buy the Allen Solly blazer

🤔 Which product do you want to buy?
💬 Your answer: Allen Solly Formal Blazer

[Searching Crew memory...]

✅ Product added to cart (Product ID: 1234)
```

#### 3️⃣ Order Tracking

```
> Show me my orders

[Customer Support Agent fetching order history...]

You have **5 orders** in total:

📦 Latest Order: #4521 (Placed: Dec 15, 2025)
   Status: Shipped ✈️

Order Status Breakdown:
- Delivered: 3 orders ✅
- Shipped: 1 order ✈️
- Pending: 1 order ⏳

Total Amount Spent: ₹12,450
```

#### 4️⃣ Exiting

```
> exit
```

## 🤖 Agents & Tasks

### Agents

| Agent                        | Role              | Responsibilities                                                |
| ---------------------------- | ----------------- | --------------------------------------------------------------- |
| **Sales Manager**            | Orchestrator      | Routes requests, coordinates flows, manages overall workflow    |
| **Query Refiner**            | Clarifier         | Detects missing info (size, budget, style) and asks user        |
| **Profile Fetcher**          | Personalization   | Retrieves user preferences, past purchases, preferred brands    |
| **Seasonal Trend Fetcher**   | Context Provider  | Supplies current season and relevant fashion categories         |
| **Inventory Agent**          | Search Specialist | Performs semantic vector search over product database           |
| **Recommendation Manager**   | Coordinator       | Combines profile, trends, and inventory into ranked suggestions |
| **Markdown Formatter**       | Presenter         | Formats product data into beautiful, readable catalogs          |
| **Buying Intent Identifier** | Intent Detector   | Asks which product to buy, retrieves ID from memory             |
| **Cart Inserter**            | Database Operator | Executes SQL INSERT to add products to cart                     |
| **Customer Support**         | Support Agent     | Handles order queries, explains statuses friendly               |
| **Order Summary**            | Aggregator        | Fetches and summarizes order history from database              |

### Tasks

Each agent executes specific tasks with clear inputs/outputs:

- **Clarify Task**: Ask 1-3 questions, return verbatim user answers
- **Profile Fetch Task**: Retrieve preferences as concise summary
- **Seasonal Trend Task**: Return season name + category list
- **Inventory Task**: Execute vector search, return JSON of top 5 products
- **Recommendation Manager Task**: Rank products by relevance, include rationale
- **Markdown Formatting Task**: Convert JSON to Markdown product catalog
- **Identify Product ID Task**: Map product name to ID from memory
- **Insert Into Cart Task**: SQL INSERT confirmation or error message
- **Customer Support Task**: Conversational order status explanation
- **Order Summary Task**: Brief stats (count, latest, statuses, total spent)

## 🛠️ Tools

### Custom Tools

| Tool                    | Description               | Usage                                                     |
| ----------------------- | ------------------------- | --------------------------------------------------------- |
| **AskUserInputTool**    | Interactive Q&A           | Prompts user for missing information                      |
| **ProfileFetchTool**    | User preference retrieval | Returns stored user attributes (brand, size, budget, fit) |
| **SeasonalTrendTool**   | Fashion trend data        | Provides current season and recommended categories        |
| **VectorSearchTool**    | Semantic product search   | Embeds query, finds similar products via pgvector         |
| **NL2SQLTool (Cart)**   | Cart database operations  | Executes SQL for cart insertions                          |
| **NL2SQLTool (Orders)** | Order database operations | Executes SQL for order queries                            |

### Tool Implementation

Tools are modularized in the `tools/` package with factory functions for easy instantiation and testing.

Example:

```python
from tools import create_vector_search_tool

vector_search_tool = create_vector_search_tool(
    db_uri="postgresql://...",
    gemini_api_key="AIzaSy..."
)

results = vector_search_tool._run(query="winter blazer", limit=5)
```

## 🗄️ Database Schema

### Products Table

```sql
CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    category TEXT,
    color TEXT,
    size TEXT,
    material TEXT,
    brand TEXT,
    price NUMERIC(10, 2),
    stock INTEGER,
    "imageURL" TEXT,
    embedding VECTOR(1536)  -- Gemini embeddings for semantic search
);
```

### Cart Table

```sql
CREATE TABLE carts (
    cartid BIGSERIAL PRIMARY KEY,
    productid INTEGER NOT NULL,
    userid TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Orders Table

```sql
CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    productid INTEGER,
    userid INTEGER,
    status TEXT DEFAULT 'pending' CHECK (
        status IN ('pending', 'confirmed', 'shipped', 'delivered', 'cancelled')
    )
);
```

## 🧰 Technologies Used

### Core Framework

- **[CrewAI](https://github.com/joaomdmoura/crewAI)**: Multi-agent orchestration framework
- **[Google Gemini](https://ai.google.dev/)**: Large language model (LLM) for agent intelligence
- **[Python 3.13+](https://www.python.org/)**: Primary programming language

### Database & Search

- **[PostgreSQL](https://www.postgresql.org/)**: Relational database
- **[pgvector](https://github.com/pgvector/pgvector)**: Vector similarity search extension
- **[psycopg2](https://pypi.org/project/psycopg2/)**: PostgreSQL adapter for Python

### AI & ML

- **Google Gemini 2.5 Pro**: Advanced reasoning and conversation
- **Gemini Embedding-001**: 1536-dimensional text embeddings
- **Vector Similarity Search**: Semantic product discovery

### Memory & Context

- **SQLite**: Long-term memory storage
- **In-Memory Context**: Short-term conversational memory
- **Embedding-based Recall**: Semantic memory retrieval

### Development Tools

- **[Pydantic](https://docs.pydantic.dev/)**: Data validation and settings management
- **[python-dotenv](https://pypi.org/project/python-dotenv/)**: Environment variable management
- **[IPython](https://ipython.org/)**: Enhanced interactive shell

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

### Reporting Issues

- Use GitHub Issues to report bugs
- Provide detailed reproduction steps
- Include system information (OS, Python version)

### Submitting Pull Requests

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes with clear commit messages
4. Write or update tests as needed
5. Ensure code follows project conventions
6. Submit a pull request with detailed description

### Development Guidelines

- Follow PEP 8 style guide
- Add docstrings to functions and classes
- Keep agents and tasks modular
- Write unit tests for new tools
- Update README for new features

## 📝 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **CrewAI Team** for the excellent multi-agent framework
- **Google** for Gemini API access and embeddings
- **PostgreSQL & pgvector** for robust vector search capabilities
- **Open Source Community** for inspiration and tools

## 📬 Contact

**Rajat Shukla**

- GitHub: [@RajatX24](https://github.com/RajatX24)
- Repository: [Retail_Agent_CrewAI_Dynamic](https://github.com/RajatX24/Retail_Agent_CrewAI_Dynamic)

## 🔮 Future Enhancements

- [ ] Web UI with React/Next.js frontend
- [ ] Voice interaction capabilities
- [ ] Multi-language support
- [ ] Advanced analytics dashboard
- [ ] Product comparison features
- [ ] Wishlist functionality
- [ ] Review and rating system
- [ ] Real-time inventory updates via webhooks
- [ ] Integration with payment gateways
- [ ] Mobile app (iOS & Android)

---

<p align="center">Made with ❤️ using CrewAI and Google Gemini</p>
<p align="center">⭐ Star this repo if you find it helpful!</p>
