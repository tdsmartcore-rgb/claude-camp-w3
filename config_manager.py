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

if __name__ == "__main__":
    data = load_config('config.json')
    print(data)