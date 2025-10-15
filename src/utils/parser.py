import re

def word_to_num(word):
    """Convert word numbers to integers (1-20, 30, 40, 50, 100)."""
    word_nums = {
        'zero': 0, 'one': 1, 'two': 2, 'three': 3, 'four': 4,
        'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9,
        'ten': 10, 'eleven': 11, 'twelve': 12, 'thirteen': 13,
        'fourteen': 14, 'fifteen': 15, 'sixteen': 16, 'seventeen': 17,
        'eighteen': 18, 'nineteen': 19, 'twenty': 20, 'thirty': 30,
        'forty': 40, 'fifty': 50, 'hundred': 100
    }
    return word_nums.get(word.lower(), None)

def parse_quantity(quantity_str):
    """Parse quantity which could be a number or word."""
    try:
        # Try to convert directly to int first
        return int(quantity_str)
    except ValueError:
        # If not a direct number, try to convert from word
        num = word_to_num(quantity_str.lower())
        if num is not None:
            return num
        # Check for compound numbers like "twenty one"
        words = quantity_str.lower().replace('-', ' ').split()
        if len(words) == 2 and words[0] in ['twenty', 'thirty', 'forty', 'fifty']:
            tens = word_to_num(words[0])
            ones = word_to_num(words[1])
            if tens is not None and ones is not None:
                return tens + ones
    return None

def parse_inventory_command(text):
    """
    Parse inventory commands from recognized text.
    
    Supported formats:
    - "Add 10 packets of milk" or "Add ten packets of milk"
    - "Sold 5 soaps" or "Sold five soaps"
    - "Delete 2 bottles of oil" or "Delete two bottles of oil"
    
    Args:
        text (str): The recognized text from speech
        
    Returns:
        dict: Parsed command with action, quantity, and product
              or error message if format is invalid
    """
    text = text.lower().strip()
    
    # Define patterns for different actions
    patterns = {
        "add": r"add\s+(\d+|\w+(?:-\w+)?(?:\s+\w+)?)\s+(.+)",
        "sell": r"sold\s+(\d+|\w+(?:-\w+)?(?:\s+\w+)?)\s+(.+)",
        "delete": r"delete\s+(\d+|\w+(?:-\w+)?(?:\s+\w+)?)\s+(.+)"
    }
    
    # Try to match each pattern
    for action, pattern in patterns.items():
        match = re.match(pattern, text)
        if match:
            try:
                quantity_str = match.group(1)
                product = match.group(2).strip()
                
                # Parse quantity (could be number or word)
                quantity = parse_quantity(quantity_str)
                if quantity is None:
                    return {"error": f"Could not understand quantity: {quantity_str}"}
                
                # Validate quantity
                if quantity <= 0:
                    return {"error": "Quantity must be greater than 0"}
                
                return {
                    "action": action,
                    "quantity": quantity,
                    "product": product
                }
            except Exception as e:
                return {"error": f"Error processing command: {str(e)}"}
    
    # If no pattern matches, return error with examples
    return {"error": "Invalid command format. Examples: 'Add 5 apples', 'Sold three soaps', 'Delete two bottles of oil'"}

def get_command_examples():
    """
    Return examples of valid command formats for user reference.
    
    Returns:
        list: List of example commands
    """
    return [
        "Add 10 packets of milk",
        "Sold 5 soaps", 
        "Delete 2 bottles of oil",
        "Add 25 apples",
        "Sold 3 bottles of water",
        "Delete 1 chocolate bar"
    ]
