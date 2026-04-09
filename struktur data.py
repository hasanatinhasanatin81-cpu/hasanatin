# Data
nama = "hasanatin"
cari = "a"

# Sequential Search
ditemukan = False
posisi = -1

for i in range(len(nama)):
    if nama[i] == cari:
        ditemukan = True
        posisi = i
        break  

# Output
if ditemukan:
    print("Huruf", cari, "pertama ditemukan pada indeks ke-", posisi)
else:
    print("Huruf tidak ditemukan")