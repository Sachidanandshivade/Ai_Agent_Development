from tools import (
    get_current_datetime,
    roll_dice,
    generate_password
)

def execute_tool(user_input):
    text = user_input.lower()
    if "clock" in text or "time" in text:
        return get_current_datetime()
    elif "roll" in text or "dice" in text:
        return roll_dice()
    elif "password" in text:
        return generate_password()
    else:
        return None