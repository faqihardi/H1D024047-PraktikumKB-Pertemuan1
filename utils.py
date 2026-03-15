from operation_data import *
import uuid
import hashlib

weapons = load_weapons()

def filter_weapons(category):
    """
    function to filter weapons based on category.
    """
    filtered = []

    for weapon in weapons:
        if weapon["category"] == category:
            filtered.append(weapon)

    return filtered

def hash_signature(data):
    """
    function to hash as signature using sha256 algorithm.
    """
    
    encoded_data = data.encode("utf-8")
    hash_object = hashlib.sha256(encoded_data)
    hex_dig = hash_object.hexdigest()
    return hex_dig    

def purchase_orders(name,age,country,weapon_code,purchase_price,signature):
    """
    funtion to process order buy.
    """
    
    buyer_data = []
    certificated_id = uuid.uuid1()
    signature = hash_signature(signature)

    for weapon in weapons:
        if weapon["code"] == weapon_code and int(weapon["price"]) == int(purchase_price) and int(weapon["stock"]) > 0:
            weapon["stock"] = str(int(weapon["stock"] - 1))
            buyer_data.append([
                name,
                age,
                country,
                weapon_code,
                weapon["name"],
                purchase_price,
                str(certificated_id),
                signature
            ])
            save_weapons(weapons)
            save_buyer_data(buyer_data)
            return True, buyer_data
   
    return False, "\nPEMBAYARAN GAGAL! Harap Masukkan Kode/Uang Pas/Stock sesuai List!"
    
    