import json
import os

def save_config(file_path, config):
    with open(file_path, 'w', encoding='utf-8') as file:
        json.dump(config, file, indent=4)   

def load_config(file_path):
    default_config = {                      
        "theme": "light",
        "language": "en",
        "font_size": 14
    }

    if not os.path.exists(file_path):
        print(f"Configuration file '{file_path}' not found, using default settings.")
        save_config(file_path, default_config)  
        return default_config

    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            config = json.load(file)
    except json.JSONDecodeError:
        print(f"Error decoding JSON from '{file_path}', using default settings.")
        save_config(file_path, default_config)
        return default_config

    return config


def display_config(config):
    
    labels = {
        "theme": "Theme",
        "language": "Language",
        "font_size": "Font Size"
    }

    print("\n========== current configuration ==========")
    for i, (key, value) in enumerate(config.items(), start=1):
        label = labels.get(key, key)   
        print(f"  {i}. {label:<10} : {value}")
    print("================================\n")


def validate_value(key, value):

    if key == "theme":
        allowed = ["light", "dark", "system"]
        if value not in allowed:
            print(f"  ❌ theme must be one of: {allowed}")
            return False
        return True

    elif key == "language":
        allowed = ["en", "zh-CN", "fr", "de"]
        if value not in allowed:
            print(f"  ❌ language must be one of: {allowed}")
            return False
        return True

    elif key == "font_size":
        
        if not value.isdigit():
            print("  ❌ font_size must be an integer.")
            return False
        
        size = int(value)
        if not (8 <= size <= 32):
            print("  ❌ font_size must be between 8 and 32.")
            return False
        return True

    else:
        print(f"  ❌ Unknown key: '{key}'")
        return False


if __name__ == "__main__":
    data = load_config("config.json")
    display_config(data)

    print(validate_value("theme", "dark"))      # True
    print(validate_value("theme", "pink"))      # False
    print(validate_value("font_size", "16"))    # True
    print(validate_value("font_size", "99"))    # False
    print(validate_value("font_size", "abc"))   # False