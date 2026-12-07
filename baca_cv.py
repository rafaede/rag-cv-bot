def baca_cv(nama_file):
    with open(nama_file, encoding="utf-8") as f:
        isi = f.read()
        potongan_cv = isi.split("\n\n")
        return potongan_cv
            
cv = baca_cv("cv.txt")
print(len(cv))