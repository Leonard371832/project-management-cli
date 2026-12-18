
from dateutil import parser as date_parser

def parse_due_date(date_str):

    """Turn a date string like 'Dec 31 2026' into '2026-12-31'."""
    
    if not date_str or not date_str.strip():
        return ""
    
    try:
        parsed = date_parser.parse(date_str.strip()) 
        return parsed.strftime("%Y-%m-%d")
    except (ValueError, TypeError):
        raise ValueError(f"Invalid due date '{date_str}'. Try e.g. '2026-12-31'.")






    