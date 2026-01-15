from app import logger
from typing import Dict, Optional
import pandas as pd
from app.config import configuration
    
def yield_basis_get_last_token_value(file_path: str, token: str) -> Optional[Dict]:
    """
    Returns the last entry by timestamp for a given token from a CSV file.
    
    Args:
        file_path: Path to the CSV file
        token: Token symbol to search for (e.g., 'WBTC', 'tBTC', 'cbBTC')
    
    Returns:
        Dictionary with timestamp, token, capacity, and tvl, or None if token not found
    """
    try:
        # Read the CSV file
        df = pd.read_csv(file_path)
        
        # Convert timestamp to datetime for proper sorting
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        
        # Filter by token
        token_df = df[df['token'] == token]
        
        # Check if token exists
        if token_df.empty:
            return None
        
        # Sort by timestamp and get the last entry
        last_entry = token_df.sort_values('timestamp').iloc[-1]
        
        # Return as dictionary with required fields
        return {
            'timestamp': last_entry['timestamp'].isoformat(),
            'token': last_entry['token'],
            'capacity': last_entry['capacity'],
            'tvl': last_entry['tvl']
        }
    
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found")
        return None
    except KeyError as e:
        print(f"Error: Missing column {e}")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None
    
def yield_basis_calculate_available_space(token: str):
    data_file_path = (
        configuration.STORAGE_FOLDER +
        configuration.STORAGE_FILE_YIELDBASIS_HISTORY_DATA
    )

    data = yield_basis_get_last_token_value(data_file_path, token)

    logger.info(f"data_file_path: {data_file_path}, data: {data}")

    available_space = (
        (100 - float(str(data['capacity']).replace("%", "")))
        * float(data['tvl']) / 100
    )

    return {
        "token": token,
        "available_space": available_space,
        "timestamp": data["timestamp"],
    }