import os

def load_weapons():
    """
    function to load all weapons data from teatfile.
    """
    
    weapons = []

    with open("data/weapons_data.txt", "r") as file:
        next(file)
        for line in file:
            code,name,category,type,price,damage,weight,stock = line.strip().split(",")

            weapons.append({
                "code": code,
                "name": name,
                "category": category,
                "type": type,
                "price": int(price),
                "damage": int(damage),
                "weight": float(weight),
                "stock": int(stock)
            })
    
    return weapons

def save_weapons(weapons):
    """
    function to save all weapons updated data into textfile.
    """
    
    with open("data/weapons_data.txt", "w") as file:
        file.write("code,name,category,type,price,damage,weight,stock\n")

        for weapon in weapons:
            file.write(",".join(map(str, weapon.values())) + "\n")

def load_ownerships():
    """
    function to load all ownership data from textfile.
    """
    
    ownerships = []

    with open("data/ownership_data.txt","r") as file:
        next(file)
        for line in file:
            name,age,country,weapon_code,weapon_name,purchase_price,certificate_id,signature = line.strip().split(",")

            ownerships.append({
                "name": name,
                "age": int(age),
                "country": country,
                "weapon_code": weapon_code,
                "weapon_name": weapon_name,
                "purchase_price": int(purchase_price),
                "certificate_id": certificate_id,
                "signature": signature
            })
    
    return ownerships

def save_buyer_data(data):
    """
    function to save buyer data into textfile
    """
    
    file_name = "data/ownership_data.txt"
    mode = "w" if not os.path.exists(file_name) else "a"

    with open(file_name, mode) as file:
        data_string = ",".join(data[0])
        file.write(f"\n{data_string}")
