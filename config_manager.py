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



def modify_config(file_path, config):
    # step 1：display valid keys for user to choose
    valid_keys = list(config.keys())
    print(f"  Valid configuration items: {valid_keys}")

    # step 2：ask user to input the key they want to modify
    key = input("  Please enter the configuration item to modify: ").strip()

    # step 3：check if the key is valid
    if key not in valid_keys:
        print(f"  ❌ '{key}' is not a valid configuration item. Please try again.")
        return config   # directly return the original configuration, make no changes

    # step 4：ask user to input the new value
    value = input(f"  Please enter the new value for '{key}': ").strip()

    # step 5：validate the new value
    if not validate_value(key, value):
        return config   # validation failed, return original configuration

    # step 6：validation passed, update the configuration
    if key == "font_size":
        config[key] = int(value)    # font_size must be stored as an integer, not a string
    else:
        config[key] = value

    # step 7：save to file
    save_config(file_path, config)
    print(f"  ✅ '{key}' has been successfully updated to '{value}'")

    return config


def main():
    file_path = "config.json"

    # step 1：read the configuration
    config = load_config(file_path)

    while True:
        # step 2：display the current configuration
        display_config(config)

        # step 3：let user choose an action
        print("  1. Modify Configuration")
        print("  2. Exit")
        choice = input("\n  Please choose an action (1/2): ").strip()

        if choice == "1":
            config = modify_config(file_path, config)
        elif choice == "2":
            print("\n  👋 Goodbye! Configuration has been saved.")
            break
        else:
            print("  ❌ Invalid choice. Please enter 1 or 2.")

if __name__ == "__main__":
    main()