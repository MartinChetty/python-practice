import json

data = {
    "name": "Martin",
    "age": 22,
    "skills": ["Java", "Python"],
    "experience":2
}

# Serialization
with open("user.json", "w") as f:
    json.dump(data, f)

# Deserialization
with open("user.json", "r") as f:
    restored_data = json.load(f)

print(restored_data)
