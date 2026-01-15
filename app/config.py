import os
import json
from dotenv import load_dotenv

load_dotenv()

def load_settings(path: str) -> dict:
    """Load JSON settings"""
    try:
        with open(path, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError as e:
        raise RuntimeError(f"Invalid JSON in settings file: {e}")

class Configuration:
    PROJECT_NAME = "DeFi Scrapper Broadcast API"
    LOG_FOLDER = "data/logs/"
    LOG_FILE = "defi_scrapper_broadcast_api.log"
    SETTINGS_FILE_PATH = "data/settings.json"

    _settings = load_settings(SETTINGS_FILE_PATH)

    # Public API settings
    # Yield Basis
    API_HOST_IP_YIELD_BASIS = _settings.get("yield_basis_api", {}).get("host", "0.0.0.0")
    API_PORT_YIELD_BASIS = _settings.get("yield_basis_api", {}).get("port", "4000")

    # Storage settings (general)
    STORAGE_FOLDER = "../defi_scraper/data/out/"
    # Storage settings (object dependent)
    # YIELDBASIS
    STORAGE_FILE_YIELDBASIS_LAST_DATA = 'yieldbasis_capacity_data.json'
    STORAGE_FILE_YIELDBASIS_HISTORY_DATA = 'yieldbasis_capacity_data_history.csv'

configuration = Configuration()