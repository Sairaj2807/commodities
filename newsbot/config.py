# newsbot/config.py
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Files
NEWS_FILE = os.path.join(BASE_DIR, "news.json")
OLD_NEWS_FILE = os.path.join(BASE_DIR, "old_news.json")
LOG_DIR = os.path.join(BASE_DIR, "logs")
os.makedirs(LOG_DIR, exist_ok=True)

# ForexFactory
FOREXFACTORY_BASE = "https://www.forexfactory.com"
FOREXFACTORY_NEWS_URL = f"{FOREXFACTORY_BASE}/news"

# DeepSeek (hardcoded as requested)
DEEPSEEK_API_KEY = "sk-2073e40be19b4848a6c94310d8259069"
DEEPSEEK_BASE_URL = "https://api.deepseek.com"
DEEPSEEK_MODEL = "deepseek-reasoner"
DEEPSEEK_URL = f"{DEEPSEEK_BASE_URL}/v1/chat/completions"

# Telegram config (hardcoded)
TELEGRAM_TOKEN = "7972579800:AAFkKkY-H5Y2rzxHOv2DgmDr4ByVlLbLRD8"
UNBIASED_GROUP_ID = -1003082308215
BIASED_GROUP_ID = -1002589959992

# Asset topics mapping
ASSET_TOPICS = {
    "OIL": 8,
    "XAU": 5,
    "Natural_Gas": 10,
    "XAG": 6,
    "DXY": 27,
    
}

# Target assets
TARGET_ASSETS = [
    "OIL", "XAU", "Natural_Gas", "XAG", "DXY", 
]
