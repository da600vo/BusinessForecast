import os
import json
from openai import OpenAI

APP_NAME = "BusinessForecastAI"

def save_api_key(api_key):

    appdata = os.getenv("APPDATA")

    config_folder = os.path.join(
        appdata,
        APP_NAME
    )

    os.makedirs(
        config_folder,
        exist_ok=True
    )

    config_file = os.path.join(
        config_folder,
        "config.json"
    )

    config = {
        "OPENAI_API_KEY": api_key
    }

    with open(config_file, "w", encoding="utf-8") as file:
        json.dump(config, file, indent=4)
        




def find_api_key():

    appdata = os.getenv("APPDATA")

    config_path = os.path.join(
        appdata,
        "BusinessForecastAI",
        "config.json"
    )

    if not os.path.exists(config_path):
        return None

    try:
        with open(config_path, "r", encoding="utf-8") as f:
            config = json.load(f)

        return config.get("OPENAI_API_KEY")

    except Exception:
        return None
    
    


def send_message(message):
    
    try:
        openai_api_key = find_api_key()
        client = OpenAI(api_key = openai_api_key)

        stream = client.responses.create(
            model="gpt-5.6",
            input=message,
            stream = True
        )

        for event in stream:
            if event.type == "response.output_text.delta":
                yield event.delta
    
    
    
    except Exception as e:
        return f"Erro: {e} al contactar el analista"