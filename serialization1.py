import pickle

data = {
    "name": "Martin",
    "skills": ["Java", "Python"],
    "experience": 2
}

# Serialization
with open("user.pkl", "wb") as file:
    pickle.dump(data, file)

# Deserialization
with open("user.pkl", "rb") as file:
    restored_data = pickle.load(file)

print(restored_data)
