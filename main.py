from servis import db

def add():
    kode_barang = input("masukan kode barang :")
    nama_barang = input("masukan nama barang :")
    jumlah_barang = int(input("masukan jumlah barang :"))
    harga_barang = int(input("masukan harga barang :").replace('.', ''))

    db.insert_barang(kode_barang, nama_barang, jumlah_barang, harga_barang)

def cek():
    item =  db.select_barang()
    for item in item:
        print(item)

def mulai():
    while True:
        opsi = int(input(" \nsilahkan pilih menu di bawah ini \n\n1.input barang\n2.cek barang\n3.selesai\n\n"))

        if opsi == 1:
            add()
        elif opsi == 2:
            cek()
        else:
            break


if __name__ == '__main__':
    mulai()



# int(input(f"hallo {nama}  \n\n1.pisang\n2.kopi\n3.madu\n4.konak\n\nsilahkan pilih menu ini :"))

# int(input(f"hallo {nama}  \n\n1.kapas\n2.sapu\n3.kain\n4.roko\n5.tambler\n\nsilahkan pilih menu ini :"))




