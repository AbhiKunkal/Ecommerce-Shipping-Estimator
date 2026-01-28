"""Weight string parser - converts '0.5kg' or '500g' to float kg value."""
import re


def parse_weight(weight_input):
    """Parse weight from string or number, returns value in kg."""
    if isinstance(weight_input, (int, float)):
        return float(weight_input)
    
    weight_str = str(weight_input).strip().lower()
    pattern = r'^(\d+\.?\d*)\s*(kg|g|kilogram|gram|kilograms|grams)?$'
    match = re.match(pattern, weight_str)
    
    if not match:
        raise ValueError(f"Invalid weight format: '{weight_input}'")
    
    value = float(match.group(1))
    unit = match.group(2) if match.group(2) else 'kg'
    
    if unit in ('g', 'gram', 'grams'):
        return round(value / 1000, 4)
    return round(value, 4)
