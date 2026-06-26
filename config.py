# Configuration file for API keys and settings.
#
# Local development reads secrets from a .env file in this project folder.
# Keep the real .env file private and use .env.example as the template.

import os
from pathlib import Path


def _load_dotenv() -> None:
    """Load simple KEY=VALUE pairs from .env into os.environ.

    This keeps the project portable without requiring an extra dependency just
    to read local secrets. Existing environment variables win, so deployment
    settings can override the local file.
    """
    env_path = Path(__file__).resolve().parent / ".env"
    if not env_path.exists():
        return

    for line in env_path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        os.environ.setdefault(key, value)


_load_dotenv()

class Config:
    # OpenAI API Configuration
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
    
    # Alternative AI Service (Anthropic) - Optional
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")  # Optional, only if using Anthropic
    
    # Financial Data APIs - Optional
    # I am leaving these here to know there are other apis that you can use in the future.
    ALPHA_VANTAGE_API_KEY = "your_alpha_vantage_key_here"  # Optional, for additional market data
    QUANDL_API_KEY = "your_quandl_key_here"  # Optional, for financial data
    
    # News and Sentiment APIs - Optional  
    # I am leaving this here to show that taviliy is a great way to use news api to get better sentiment analysis.
    TAVILY_API_KEY = "your_tavily_key_here"  # Optional, for news sentiment analysis
    
    # Database Configuration
    #TODO:  Change this to your local database if you want to use a database.
    DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://localhost/trading_db")  # Update with your database URL if needed
    
    # Application Settings
    DEFAULT_SYMBOL = "AAPL"
    CACHE_TIMEOUT_HOURS = 12
    
    # AI Model Settings
    DEFAULT_AI_MODEL = "gpt-4o"  # or "claude-sonnet-4-20250514" if using Anthropic
    USE_OPENAI = True  # Set to False to use Anthropic instead

# Instructions for setup:
# 1. Copy .env.example to .env
# 2. Replace OPENAI_API_KEY with your actual OpenAI API key
# 3. For local database, install PostgreSQL or use SQLite by changing DATABASE_URL
