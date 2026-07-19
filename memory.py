import json

MEMORY_FILE = "memory.json"


def load_memory():
    with open(MEMORY_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_memory(data):
    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def get_user_info(memory, key):
    if "user" not in memory:
        return None

    return memory["user"].get(key)