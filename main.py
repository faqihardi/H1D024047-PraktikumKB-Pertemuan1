from operation_data import *
from show_data import *
from utils import *
from rich.progress import Progress
import time

def menu():
    print("""
Silakan pilih salah satu opsi:
[1]. Lihat Data Kepemilikan Senjata
[2]. Beli Senjata
[X]. Keluar
    """)

def list_category():
    print("""
KATEGORI SENJATA
[1]. Meeles
[2]. Pistols
[3]. Submachine Guns (SMG)
[4]. Shotguns
[5]. Machine Guns
[6]. Assault Rifles (AR)
[7]. Snipers
[X]. Keluar
    """)

if __name__ == "__main__":
    weapons = load_weapons()

    print("=== Welcome to Ambagun W Markets ===")
    while (True):
        menu()
        pilihan = input("> Masukan pilihan Anda [0/1/2]: ").lower()
        if pilihan == "1":
            data_ownership = load_ownerships()
            show_ownerships(data_ownership)
            while True:
                if input("> Tekan 'X' untuk Keluar: ").lower() == "x":
                    break
                else:
                    print("Input tidak Valid!!!")
        elif pilihan == "2":
            list_category()
            pilihan_category = input("> Masukkan pilihan Anda [0/1/2/...]: ").lower()
            match pilihan_category:
                case "1":
                    melee_weapons = filter_weapons("melee")
                    show_weapons(melee_weapons, "melee")
                case "2":
                    pistols_weapons = filter_weapons("pistols")
                    show_weapons(pistols_weapons, "pistols")
                case "3":
                    smg_weapons = filter_weapons("smg")
                    show_weapons(smg_weapons, "smg")
                case "4":
                    shotgun_weapons = filter_weapons("shotgun")
                    show_weapons(shotgun_weapons, "shotgun")
                case "5":
                    machinegun_weapons = filter_weapons("lmg")
                    show_weapons(machinegun_weapons, "lmg")
                case "6":
                    assault_weapons = filter_weapons("ar")
                    show_weapons(assault_weapons, "ar")
                case "7":
                    sniper_weapons = filter_weapons("sniper")
                    show_weapons(sniper_weapons, "sniper")
                case "x":
                    continue
                case _:
                    print("Input tidak valid!!!")
                    continue
            while True:
                print("""
[1]. Beli Senjata
[X]. Keluar
                """
                )
                pilihan_beli = input("> Masukaan pilihan Anda [1/X]: ").lower()
                if pilihan_beli == "1":
                    name_buyer = input("> Nama: ")
                    age = input("> Umur: ")
                    country = input("> Negara: ")
                    weapon_code = input("> Kode Senjata: ")
                    purchase_price = input("> Masukan Uang: ")
                    signature = input("> Tanda Tangan: ")
                    process, data = purchase_orders(name_buyer,age,country,weapon_code,purchase_price,signature)

                    if process:
                        print("\n[PROCESSING] MEMPROSES PEMBELIAN...\n")
                        with Progress() as progress:
                            task = progress.add_task("Processing...", total=100)
                            for i in range(100):
                                time.sleep(0.1)
                                progress.update(task, advance=1)

                        time.sleep(1.5)
                        print(f"\nYth. Mr. {data[0][0]} berhasil membeli {data[0][4]} bersetifikast {data[0][6]}")
                    else:
                        print(data)

                elif pilihan_beli == "x":
                    break
                else:
                    print("Input tidak valid!!!")
                    continue
                
        elif pilihan == "x":
           break
        else:
            print("Input tidak valid!!!")
            continue

    print("\n=== TERIMA KASIH DAN SAMPAI JUMPA LAGI ===")