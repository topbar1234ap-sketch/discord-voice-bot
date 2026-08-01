import json
import os

FILE = "data.json"


def load():
    if not os.path.exists(FILE):
        with open(FILE, "w") as f:
            json.dump({}, f)

    with open(FILE, "r") as f:
        return json.load(f)


def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


def add_owner(channel_id, owner_id):
    data = load()
    data[str(channel_id)] = owner_id
    save(data)


def remove_owner(channel_id):
    data = load()

    if str(channel_id) in data:
        del data[str(channel_id)]
        save(data)


def is_owner(channel_id, user_id):
    data = load()
    return data.get(str(channel_id)) == user_id


def get_owner(channel_id):
    data = load()
    return data.get(str(channel_id))