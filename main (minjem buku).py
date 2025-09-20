import json


with open('peminjaman_buku.json', "r") as f:
    data = json.load(f)

totalminjem = 0
totalbelumkembali = 0
belumkembali_list = []

for player in data['player']:
    nama = player['nama']
    for pinjam in player['pinjam']:
        totalminjem += 1
        if pinjam['kembali'] == False:
          totalbelumkembali += 1
          belumkembali_list.append(f"- {nama} : {pinjam ['judul']} ({pinjam['tanggal']})")

print("Belum kembali: ")
for item in belumkembali_list:
    print(item)
print(f"\nTotal dipinjam: {totalminjem} | Belum kembali: {totalbelumkembali}")







