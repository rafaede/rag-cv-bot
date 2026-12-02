def baca_potongan(nama_file):
    with open(nama_file,"r",  encoding="utf-8") as f:
        isi = f.read()
        potongan = isi.split("PROJECT")
        potongan_bersih = potongan[1:]
        return potongan_bersih
    
v = baca_potongan("catatan_project.txt")
print(len(v))   
