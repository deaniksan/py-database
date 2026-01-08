import mysql.connector

db = mysql.connector.connect(
  host="localhost",
  user="root",
  password="",
  database="toko_py"
)

# print(db.is_connected())



def insert_barang(kode_barang, nama_barang, jumlah_barang, harga_barang):
    cursor = db.cursor()
    cursor.execute("INSERT INTO barang (kode_barang, nama_barang, jumlah_barang, harga_barang) VALUES (%s, %s, %s, %s)", (kode_barang, nama_barang, jumlah_barang, harga_barang))
    db.commit()

    if cursor.rowcount > 0:
        print("data di simpan")
    else:
        print("gagal menyipan data ")
        

def select_barang():
    cursor = db.cursor()
    cursor.execute("SELECT * FROM barang")
    return cursor.fetchall()
    