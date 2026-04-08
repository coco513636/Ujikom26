from database import execute_query
from datetime import datetime
import hashlib


def hash_password(password):
    """Hash password menggunakan SHA256"""
    return hashlib.sha256(password.encode()).hexdigest()

def verify_login(username, password):
    hashed = hash_password(password)
    query = "SELECT * FROM tb_user WHERE username = %s AND password = %s AND status_aktif = 1 LIMIT 1"
    result = execute_query(query, (username, hashed), fetch=True)
    return result[0] if result else None

def get_all_users():
    query = """SELECT u.id_user, u.nama_lengkap, u.username, u.role, u.status_aktif, u.id_area, a.nama_area
               FROM tb_user u
               LEFT JOIN tb_area_parkir a ON u.id_area = a.id_area"""
    return execute_query(query, fetch=True)

def get_user_by_id(id_user):
    query = "SELECT * FROM tb_user WHERE id_user = %s LIMIT 1"
    result = execute_query(query, (id_user,), fetch=True)
    return result[0] if result else None

def create_user(nama, username, password, role, id_area=None):
    hashed = hash_password(password)
    query = "INSERT INTO tb_user (nama_lengkap, username, password, role, id_area) VALUES (%s, %s, %s, %s, %s)"
    return execute_query(query, (nama, username, hashed, role, id_area))

def update_user(id_user, nama, username, role, status_aktif, id_area=None):
    query = "UPDATE tb_user SET nama_lengkap=%s, username=%s, role=%s, status_aktif=%s, id_area=%s WHERE id_user=%s"
    return execute_query(query, (nama, username, role, status_aktif, id_area, id_user))

def update_user_password(id_user, password):
    hashed = hash_password(password)
    query = "UPDATE tb_user SET password=%s WHERE id_user=%s"
    return execute_query(query, (hashed, id_user))

def delete_user(id_user):
    execute_query("DELETE FROM tb_log_aktivitas WHERE id_user=%s", (id_user,))
    query = "DELETE FROM tb_user WHERE id_user=%s"
    return execute_query(query, (id_user,))

def get_all_tarif():
    query = "SELECT * FROM tb_tarif"
    return execute_query(query, fetch=True)

def get_tarif_by_jenis(jenis):
    query = "SELECT * FROM tb_tarif WHERE jenis_kendaraan = %s LIMIT 1"
    result = execute_query(query, (jenis,), fetch=True)
    return result[0] if result else None

def create_tarif(jenis, tarif):
    query = "INSERT INTO tb_tarif (jenis_kendaraan, tarif_per_jam) VALUES (%s, %s)"
    return execute_query(query, (jenis, tarif))

def update_tarif(id_tarif, jenis, tarif):
    query = "UPDATE tb_tarif SET jenis_kendaraan=%s, tarif_per_jam=%s WHERE id_tarif=%s"
    return execute_query(query, (jenis, tarif, id_tarif))

def delete_tarif(id_tarif):

    cek = execute_query("SELECT COUNT(*) as jumlah FROM tb_transaksi WHERE id_tarif=%s AND status='masuk'", (id_tarif,), fetch=True)
    if cek and cek[0]['jumlah'] > 0:
        return False  
   
    execute_query("UPDATE tb_transaksi SET id_tarif=NULL WHERE id_tarif=%s", (id_tarif,))
    query = "DELETE FROM tb_tarif WHERE id_tarif=%s"
    return execute_query(query, (id_tarif,))

def get_all_area():
    query = "SELECT * FROM tb_area_parkir"
    return execute_query(query, fetch=True)

def get_area_by_id(id_area):
    query = "SELECT * FROM tb_area_parkir WHERE id_area = %s LIMIT 1"
    result = execute_query(query, (id_area,), fetch=True)
    return result[0] if result else None

def create_area(nama, kapasitas):
    query = "INSERT INTO tb_area_parkir (nama_area, kapasitas, terisi) VALUES (%s, %s, 0)"
    return execute_query(query, (nama, kapasitas))

def update_area(id_area, nama, kapasitas):
    query = "UPDATE tb_area_parkir SET nama_area=%s, kapasitas=%s WHERE id_area=%s"
    return execute_query(query, (nama, kapasitas, id_area))

def delete_area(id_area):

    cek = execute_query("SELECT COUNT(*) as jumlah FROM tb_transaksi WHERE id_area=%s AND status='masuk'", (id_area,), fetch=True)
    if cek and cek[0]['jumlah'] > 0:
        return False

    execute_query("UPDATE tb_transaksi SET id_area=NULL WHERE id_area=%s", (id_area,))
    execute_query("UPDATE tb_user SET id_area=NULL WHERE id_area=%s", (id_area,))
    query = "DELETE FROM tb_area_parkir WHERE id_area=%s"
    return execute_query(query, (id_area,))

def update_area_terisi(id_area, increment=True):
    if increment:
        query = "UPDATE tb_area_parkir SET terisi = terisi + 1 WHERE id_area=%s"
    else:
        query = "UPDATE tb_area_parkir SET terisi = terisi - 1 WHERE id_area=%s AND terisi > 0"
    return execute_query(query, (id_area,))


def get_all_kendaraan():
    query = "SELECT k.*, u.nama_lengkap as nama_user FROM tb_kendaraan k LEFT JOIN tb_user u ON k.id_user = u.id_user"
    return execute_query(query, fetch=True)

def get_kendaraan_by_plat(plat):
    query = "SELECT * FROM tb_kendaraan WHERE plat_nomor = %s LIMIT 1"
    result = execute_query(query, (plat,), fetch=True)
    return result[0] if result else None

def create_kendaraan(plat, jenis, warna, pemilik, id_user=None):
    query = "INSERT INTO tb_kendaraan (plat_nomor, jenis_kendaraan, warna, pemilik, id_user) VALUES (%s, %s, %s, %s, %s)"
    return execute_query(query, (plat, jenis, warna, pemilik, id_user))

def update_kendaraan(id_kendaraan, plat, jenis, warna, pemilik):
    query = "UPDATE tb_kendaraan SET plat_nomor=%s, jenis_kendaraan=%s, warna=%s, pemilik=%s WHERE id_kendaraan=%s"
    return execute_query(query, (plat, jenis, warna, pemilik, id_kendaraan))

def delete_kendaraan(id_kendaraan):
    """Delete kendaraan - cek dulu apakah ada transaksi"""

    query_check = "SELECT COUNT(*) as jumlah FROM tb_transaksi WHERE id_kendaraan=%s"
    result = execute_query(query_check, (id_kendaraan,), fetch=True)
    
    if result and result[0]['jumlah'] > 0:
        return False
    
    query = "DELETE FROM tb_kendaraan WHERE id_kendaraan=%s"
    return execute_query(query, (id_kendaraan,))


def create_transaksi_masuk(id_kendaraan, id_tarif, id_user, id_area):
    waktu_masuk = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    query = """INSERT INTO tb_transaksi (id_kendaraan, waktu_masuk, id_tarif, status, id_user, id_area) 
               VALUES (%s, %s, %s, 'masuk', %s, %s)"""
    result = execute_query(query, (id_kendaraan, waktu_masuk, id_tarif, id_user, id_area))
    
    if result:
        update_area_terisi(id_area, increment=True)
        query_id = "SELECT LAST_INSERT_ID() as id"
        result_id = execute_query(query_id, fetch=True)
        return result_id[0]['id'] if result_id else None
    return None

def update_transaksi_keluar(id_parkir, id_user):
    waktu_keluar = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    query_get = """SELECT t.*, tar.tarif_per_jam, t.id_area
                   FROM tb_transaksi t 
                   JOIN tb_tarif tar ON t.id_tarif = tar.id_tarif 
                   WHERE t.id_parkir = %s AND t.status = 'masuk' LIMIT 1"""
    transaksi = execute_query(query_get, (id_parkir,), fetch=True)
    
    if not transaksi:
        return None
    
    transaksi = transaksi[0]
    
    waktu_masuk = transaksi['waktu_masuk']
    waktu_keluar_dt = datetime.strptime(waktu_keluar, '%Y-%m-%d %H:%M:%S')
    durasi_detik = (waktu_keluar_dt - waktu_masuk).total_seconds()
    durasi_jam = int(durasi_detik / 3600) + (1 if durasi_detik % 3600 > 0 else 0)
    durasi_jam = max(1, durasi_jam)
    
    biaya = durasi_jam * float(transaksi['tarif_per_jam'])
    
    query_update = """UPDATE tb_transaksi 
                      SET waktu_keluar=%s, durasi_jam=%s, biaya_total=%s, status='keluar' 
                      WHERE id_parkir=%s"""
    execute_query(query_update, (waktu_keluar, durasi_jam, biaya, id_parkir))

    update_area_terisi(transaksi['id_area'], increment=False)

    query_final = """SELECT t.*, k.plat_nomor, k.jenis_kendaraan, tar.tarif_per_jam, a.nama_area
                     FROM tb_transaksi t
                     JOIN tb_kendaraan k ON t.id_kendaraan = k.id_kendaraan
                     JOIN tb_tarif tar ON t.id_tarif = tar.id_tarif
                     LEFT JOIN tb_area_parkir a ON t.id_area = a.id_area
                     WHERE t.id_parkir = %s LIMIT 1"""
    result = execute_query(query_final, (id_parkir,), fetch=True)
    return result[0] if result else None

def get_transaksi_aktif(id_area=None):
    """Ambil transaksi yang masih aktif (belum keluar)"""
    if id_area:
        query = """SELECT t.*, k.plat_nomor, k.jenis_kendaraan, a.nama_area
                   FROM tb_transaksi t
                   JOIN tb_kendaraan k ON t.id_kendaraan = k.id_kendaraan
                   LEFT JOIN tb_area_parkir a ON t.id_area = a.id_area
                   WHERE t.status = 'masuk' AND t.id_area = %s
                   ORDER BY t.waktu_masuk DESC"""
        return execute_query(query, (id_area,), fetch=True)
    else:
        query = """SELECT t.*, k.plat_nomor, k.jenis_kendaraan, a.nama_area
                   FROM tb_transaksi t
                   JOIN tb_kendaraan k ON t.id_kendaraan = k.id_kendaraan
                   LEFT JOIN tb_area_parkir a ON t.id_area = a.id_area
                   WHERE t.status = 'masuk'
                   ORDER BY t.waktu_masuk DESC"""
        return execute_query(query, fetch=True)

def get_rekap_transaksi(tanggal_awal, tanggal_akhir):
    query = """SELECT t.*, k.plat_nomor, k.jenis_kendaraan, u.nama_lengkap as petugas, a.nama_area
               FROM tb_transaksi t
               JOIN tb_kendaraan k ON t.id_kendaraan = k.id_kendaraan
               LEFT JOIN tb_user u ON t.id_user = u.id_user
               LEFT JOIN tb_area_parkir a ON t.id_area = a.id_area
               WHERE t.status = 'keluar' 
               AND DATE(t.waktu_keluar) BETWEEN %s AND %s
               ORDER BY t.waktu_keluar DESC"""
    transaksi = execute_query(query, (tanggal_awal, tanggal_akhir), fetch=True)

    total = sum([float(t['biaya_total']) for t in transaksi]) if transaksi else 0
    
    return {
        'transaksi': transaksi,
        'total': total,
        'jumlah': len(transaksi) if transaksi else 0
    }


def create_log(id_user, aktivitas):
    waktu = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    query = "INSERT INTO tb_log_aktivitas (id_user, aktivitas, waktu_aktivitas) VALUES (%s, %s, %s)"
    return execute_query(query, (id_user, aktivitas, waktu))

def get_all_logs(limit=100):
    query = """SELECT l.*, u.nama_lengkap, u.role 
               FROM tb_log_aktivitas l
               JOIN tb_user u ON l.id_user = u.id_user
               ORDER BY l.waktu_aktivitas DESC
               LIMIT %s"""
    return execute_query(query, (limit,), fetch=True)
