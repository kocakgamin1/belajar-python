n = int(input("baris "))
l = int (input("kolom "))
data = []

for baris in range(1, n):
  baris_p = []
  for kolom in range(1, l):
    a = int(input(f"masukan angka baris {baris} kolom {kolom} "))
    baris_p.append(a)
  data.append(baris_p)

for baris in data:
  print(baris)
