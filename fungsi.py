def c_ke_f (c):
    f = (c * 9/5) + 32
    return f
def ganjil_genap (n):
    if n % 2 == 0:
        return "genap"
    else:
        return "ganjil"
def rata_rata (a, b, c):
    return (a + b + c) / 3

convert = input("masukan suhu dalam celcius: ")
c = float(convert)

ganjil_genap_input = int(input("masukan angka untuk cek ganjil/genap: "))
ga_gn = ganjil_genap(ganjil_genap_input)

rata_rata_input1 = float(input("masukan angka pertama untuk rata-rata: "))
rata_rata_input2 = float(input("masukan angka kedua untuk rata-rata: "))
rata_rata_input3 = float(input("masukan angka ketiga untuk rata-rata: "))
rata_rata_hasil = rata_rata(rata_rata_input1, rata_rata_input2, rata_rata_input3)

print(f"hasil konversi suhu: {c} celcius = {c_ke_f(c)} fahrenheit")
print(f"hasil cek ganjil/genap: {ganjil_genap_input} adalah {ga_gn}")2
print(f"hasil rata-rata: {rata_rata_input1}, {rata_rata_input2}, {rata_rata_input3} = {rata_rata_hasil}")