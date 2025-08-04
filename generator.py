import random
dummy_names = ["Valeria", "Lalinde", "Sergio", "Tomas", "Juan", "Kris", "Delia"]

def generate_trans():
    sender, receiver = random.sample(dummy_names, 2) 
    value = random.randint(1, 100)
    return {
        'sender': sender,
        'receiver': receiver,
        'value': value
    }

