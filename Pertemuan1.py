import random
import datetime

print("=== KASIR SEDERHANA ===\n")

belanjaan = []  # list
total = 0

while True:
    print("\n1. Tambah barang")
    print("2. Lihat keranjang")
    print("3. Bayar")
    print("4. Keluar")
    
    menu = input("Pilih: ")
    
    if menu == '1':
        barang = input("Nama barang: ")
        harga = int(input("Harga: "))
        belanjaan.append([barang, harga])
        total += harga
        print(f"{barang} ditambahkan!")
        
    elif menu == '2':
        if belanjaan:
            for i in belanjaan:
                print(f"{i[0]}: Rp{i[1]}")
            print(f"Total: Rp{total}")
        else:
            print("Keranjang kosong")
            
    elif menu == '3':
        if belanjaan:
            diskon = random.randint(0, 20)
            bayar = total - (total * diskon / 100)
            print(f"Diskon: {diskon}%")
            print(f"Total bayar: Rp{bayar}")
            print(datetime.datetime.now())
            belanjaan = []
            total = 0
        else:
            print("Tidak ada belanjaan")
            
    elif menu == '4':
        print("Terima kasih!")
        break
        
    else:
        print("Menu tidak ada")