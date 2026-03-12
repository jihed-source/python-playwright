"""Central config — reads from .env or environment variables."""
import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL  = os.getenv("BASE_URL", "https://demo.nopcommerce.com")
BROWSER   = os.getenv("BROWSER", "chromium")
HEADLESS  = os.getenv("HEADLESS", "true").lower() == "true"
SLOW_MO   = int(os.getenv("SLOW_MO", "0"))
