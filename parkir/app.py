from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
from config import Config
import models
from datetime import datetime
import midtransclient
import hashlib

app = Flask(__name__)
app.config.from_object(Config)

def get_midtrans_snap():
    return midtransclient.Snap(
        is_production=Config.MIDTRANS_IS_PRODUCTION,
        server_key=Config.MIDTRANS_SERVER_KEY,
        client_key=Config.MIDTRANS_CLIENT_KEY
    )


def login_required(role=None):
    """Decorator untuk cek login"""
    def decorator(f):
        def wrapper(*args, **kwargs):
            if 'user_id' not in session:
                return redirect(url_for('login'))
            if role and session.get('role') not in role:
                return "Akses Ditolak", 403
            return f(*args, **kwargs)
        wrapper.__name__ = f.__name__
        return wrapper
    return decorator

@app.route('/')
def index():
    if 'user_id' in session:
        role = session.get('role')
        return redirect(url_for(f'dashboard_{role}'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = models.verify_login(username, password)
        if user:
            session['user_id'] = user['id_user']
            session['username'] = user['username']
            session['nama'] = user['nama_lengkap']
            session['role'] = user['role']
            session['id_area'] = user.get('id_area')
            
            models.create_log(user['id_user'], f"Login - {user['role']}")
            
            return redirect(url_for(f"dashboard_{user['role']}"))
        else:
            return render_template('login.html', error="Username atau password salah")
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """Route Logout"""
    if 'user_id' in session:
        models.create_log(session['user_id'], "Logout")
    session.clear()
    return redirect(url_for('login'))


@app.route('/dashboard/admin')
@login_required(role=['admin'])
def dashboard_admin():
    return render_template('dashboard_admin.html')

@app.route('/dashboard/petugas')
@login_required(role=['petugas'])
def dashboard_petugas():
    return render_template('dashboard_petugas.html')

@app.route('/dashboard/owner')
@login_required(role=['owner'])
def dashboard_owner():
    return render_template('dashboard_owner.html')


@app.route('/user')
@login_required(role=['admin'])
def user_list():
    users = models.get_all_users()
    areas = models.get_all_area()
    return render_template('user.html', users=users, areas=areas)

@app.route('/user/create', methods=['POST'])
@login_required(role=['admin'])
def user_create():
    nama = request.form.get('nama')
    username = request.form.get('username')
    password = request.form.get('password')
    role = request.form.get('role')
    id_area = request.form.get('id_area') if role == 'petugas' else None
    
    models.create_user(nama, username, password, role, id_area)
    models.create_log(session['user_id'], f"Create User: {username}")
    flash('User berhasil ditambahkan', 'success')
    return redirect(url_for('user_list'))

@app.route('/user/update/<int:id>', methods=['POST'])
@login_required(role=['admin'])
def user_update(id):
    nama = request.form.get('nama')
    username = request.form.get('username')
    role = request.form.get('role')
    status = request.form.get('status_aktif', 1)
    password = request.form.get('password')
    id_area = request.form.get('id_area') if role == 'petugas' else None
    
    models.update_user(id, nama, username, role, status, id_area)
    if password:
        models.update_user_password(id, password)
    
    models.create_log(session['user_id'], f"Update User: {username}")
    flash('User berhasil diupdate', 'success')
    return redirect(url_for('user_list'))

@app.route('/user/delete/<int:id>')
@login_required(role=['admin'])
def user_delete(id):
    models.delete_user(id)
    models.create_log(session['user_id'], f"Delete User ID: {id}")
    flash('User berhasil dihapus', 'success')
    return redirect(url_for('user_list'))


@app.route('/tarif')
@login_required(role=['admin'])
def tarif_list():
    tarif = models.get_all_tarif()
    return render_template('tarif.html', tarif=tarif)

@app.route('/tarif/create', methods=['POST'])
@login_required(role=['admin'])
def tarif_create():
    jenis = request.form.get('jenis')
    tarif = request.form.get('tarif')
    
    models.create_tarif(jenis, tarif)
    models.create_log(session['user_id'], f"Create Tarif: {jenis}")
    flash('Tarif berhasil ditambahkan', 'success')
    return redirect(url_for('tarif_list'))

@app.route('/tarif/update/<int:id>', methods=['POST'])
@login_required(role=['admin'])
def tarif_update(id):
    jenis = request.form.get('jenis')
    tarif = request.form.get('tarif')
    
    models.update_tarif(id, jenis, tarif)
    models.create_log(session['user_id'], f"Update Tarif: {jenis}")
    flash('Tarif berhasil diupdate', 'success')
    return redirect(url_for('tarif_list'))

@app.route('/tarif/delete/<int:id>')
@login_required(role=['admin'])
def tarif_delete(id):
    result = models.delete_tarif(id)
    if result is False:
        flash('Tarif tidak dapat dihapus karena masih digunakan di transaksi aktif', 'danger')
    else:
        models.create_log(session['user_id'], f"Delete Tarif ID: {id}")
        flash('Tarif berhasil dihapus', 'success')
    return redirect(url_for('tarif_list'))


@app.route('/area')
@login_required(role=['admin'])
def area_list():
    areas = models.get_all_area()
    return render_template('area.html', areas=areas)

@app.route('/area/create', methods=['POST'])
@login_required(role=['admin'])
def area_create():
    nama = request.form.get('nama')
    kapasitas = request.form.get('kapasitas')
    
    models.create_area(nama, kapasitas)
    models.create_log(session['user_id'], f"Create Area: {nama}")
    flash('Area parkir berhasil ditambahkan', 'success')
    return redirect(url_for('area_list'))

@app.route('/area/update/<int:id>', methods=['POST'])
@login_required(role=['admin'])
def area_update(id):
    nama = request.form.get('nama')
    kapasitas = request.form.get('kapasitas')
    
    models.update_area(id, nama, kapasitas)
    models.create_log(session['user_id'], f"Update Area: {nama}")
    flash('Area parkir berhasil diupdate', 'success')
    return redirect(url_for('area_list'))

@app.route('/area/delete/<int:id>')
@login_required(role=['admin'])
def area_delete(id):
    result = models.delete_area(id)
    if result is False:
        flash('Area tidak dapat dihapus karena masih ada kendaraan yang parkir', 'danger')
    else:
        models.create_log(session['user_id'], f"Delete Area ID: {id}")
        flash('Area parkir berhasil dihapus', 'success')
    return redirect(url_for('area_list'))


@app.route('/kendaraan')
@login_required(role=['admin'])
def kendaraan_list():
    kendaraan = models.get_all_kendaraan()
    return render_template('kendaraan.html', kendaraan=kendaraan)

@app.route('/kendaraan/create', methods=['POST'])
@login_required(role=['admin'])
def kendaraan_create():
    plat = request.form.get('plat')
    jenis = request.form.get('jenis')
    warna = request.form.get('warna')
    pemilik = request.form.get('pemilik')
    
    models.create_kendaraan(plat, jenis, warna, pemilik)
    models.create_log(session['user_id'], f"Create Kendaraan: {plat}")
    flash('Kendaraan berhasil ditambahkan', 'success')
    return redirect(url_for('kendaraan_list'))

@app.route('/kendaraan/update/<int:id>', methods=['POST'])
@login_required(role=['admin'])
def kendaraan_update(id):
    plat = request.form.get('plat')
    jenis = request.form.get('jenis')
    warna = request.form.get('warna')
    pemilik = request.form.get('pemilik')
    
    models.update_kendaraan(id, plat, jenis, warna, pemilik)
    models.create_log(session['user_id'], f"Update Kendaraan: {plat}")
    flash('Kendaraan berhasil diupdate', 'success')
    return redirect(url_for('kendaraan_list'))

@app.route('/kendaraan/delete/<int:id>')
@login_required(role=['admin'])
def kendaraan_delete(id):
    result = models.delete_kendaraan(id)
    if result:
        models.create_log(session['user_id'], f"Delete Kendaraan ID: {id}")
        flash('Kendaraan berhasil dihapus', 'success')
    else:
        flash('Kendaraan tidak dapat dihapus karena memiliki riwayat transaksi', 'danger')
    return redirect(url_for('kendaraan_list'))


@app.route('/log')
@login_required(role=['admin'])
def log_list():
    logs = models.get_all_logs(limit=200)
    return render_template('log.html', logs=logs)


@app.route('/transaksi')
@login_required(role=['petugas'])
def transaksi_list():

    id_area = session.get('id_area')
    
    if not id_area:
        return "Petugas belum di-assign ke area parkir. Hubungi admin.", 403
    
    transaksi = models.get_transaksi_aktif(id_area)
    areas = [models.get_area_by_id(id_area)]
    tarif = models.get_all_tarif()
    return render_template('transaksi.html', transaksi=transaksi, areas=areas, tarif=tarif)

@app.route('/transaksi/masuk', methods=['POST'])
@login_required(role=['petugas'])
def transaksi_masuk():
    plat = request.form.get('plat')
    jenis = request.form.get('jenis')
    warna = request.form.get('warna')
    pemilik = request.form.get('pemilik')
    id_area = session.get('id_area')
    
    if not id_area:
        flash('Petugas belum di-assign ke area parkir. Hubungi admin.', 'danger')
        return redirect(url_for('transaksi_list'))

    kendaraan = models.get_kendaraan_by_plat(plat)
    if not kendaraan:
        models.create_kendaraan(plat, jenis, warna, pemilik, session['user_id'])
        kendaraan = models.get_kendaraan_by_plat(plat)
    

    tarif = models.get_tarif_by_jenis(jenis)
    if not tarif:
        flash('Tarif tidak ditemukan', 'danger')
        return redirect(url_for('transaksi_list'))

    id_parkir = models.create_transaksi_masuk(
        kendaraan['id_kendaraan'],
        tarif['id_tarif'],
        session['user_id'],
        id_area
    )
    
    models.create_log(session['user_id'], f"Transaksi Masuk: {plat}")
    flash(f'Kendaraan {plat} berhasil masuk', 'success')
    return redirect(url_for('transaksi_list'))

@app.route('/transaksi/keluar-tunai/<int:id>')
@login_required(role=['petugas'])
def transaksi_keluar_tunai(id):
    """Proses keluar dengan pembayaran tunai - langsung cetak struk"""
    transaksi = models.update_transaksi_keluar(id, session['user_id'])
    if transaksi:
        models.create_log(session['user_id'], f"Transaksi Keluar (Tunai): {transaksi['plat_nomor']}")
        return redirect(url_for('cetak_struk', id=id))
    flash('Transaksi tidak ditemukan atau sudah selesai', 'danger')
    return redirect(url_for('transaksi_list'))


@app.route('/transaksi/keluar/<int:id>')
@login_required(role=['petugas'])
def transaksi_keluar(id):
    """Hitung biaya dan buat transaksi Midtrans"""
    from database import execute_query, execute_query as dq
    query = """SELECT t.*, k.plat_nomor, k.jenis_kendaraan, tar.tarif_per_jam
               FROM tb_transaksi t
               JOIN tb_kendaraan k ON t.id_kendaraan = k.id_kendaraan
               JOIN tb_tarif tar ON t.id_tarif = tar.id_tarif
               WHERE t.id_parkir = %s AND t.status = 'masuk' LIMIT 1"""
    transaksi = execute_query(query, (id,), fetch=True)
    if not transaksi:
        flash('Transaksi tidak ditemukan atau sudah selesai', 'danger')
        return redirect(url_for('transaksi_list'))

    t = transaksi[0]
    waktu_keluar_dt = datetime.now()
    durasi_detik = (waktu_keluar_dt - t['waktu_masuk']).total_seconds()
    durasi_jam = int(durasi_detik / 3600) + (1 if durasi_detik % 3600 > 0 else 0)
    durasi_jam = max(1, durasi_jam)
    biaya = int(durasi_jam * float(t['tarif_per_jam']))

    order_id = f"PARKIR-{id}-{int(waktu_keluar_dt.timestamp())}"

    try:
        snap = get_midtrans_snap()
        transaction = snap.create_transaction({
            "transaction_details": {"order_id": order_id, "gross_amount": biaya},
            "item_details": [{"id": f"parkir-{id}", "price": biaya, "quantity": 1,
                               "name": f"Parkir {t['plat_nomor']} ({durasi_jam} jam)"}],
            "customer_details": {"first_name": "Pelanggan Parkir"}
        })
        snap_token = transaction['token']

        actions = transaction.get('actions', [])
        qr_url = ''
        for action in actions:
            if action.get('name') in ('generate-qr-code', 'deeplink-redirect'):
                qr_url = action.get('url', '')
                break
        print(f"[transaksi_keluar] order_id={order_id}, token={snap_token[:20]}..., actions={actions}")
        dq("UPDATE tb_transaksi SET midtrans_order_id=%s WHERE id_parkir=%s", (order_id, id))
    except Exception as e:
        print(f"Midtrans Error: {e}")
        flash('Gagal membuat transaksi pembayaran. Coba lagi.', 'danger')
        return redirect(url_for('transaksi_list'))

    return render_template('pembayaran.html',
        id_parkir=id, plat=t['plat_nomor'], jenis=t['jenis_kendaraan'],
        durasi=durasi_jam, biaya=biaya, snap_token=snap_token,
        order_id=order_id, client_key=Config.MIDTRANS_CLIENT_KEY
    )


@app.route('/transaksi/selesai-bayar')
@login_required(role=['petugas'])
def selesai_bayar():
    """Midtrans redirect ke sini setelah pembayaran selesai"""
    order_id = request.args.get('order_id', '')
    transaction_status = request.args.get('transaction_status', '')
    print(f"[selesai_bayar] args={dict(request.args)}")

    if not order_id:
        flash('Data pembayaran tidak valid.', 'danger')
        return redirect(url_for('transaksi_list'))

    from database import execute_query as dq
    row = dq("SELECT id_parkir FROM tb_transaksi WHERE midtrans_order_id=%s AND status='masuk' LIMIT 1", (order_id,), fetch=True)
    if not row:
        
        row2 = dq("SELECT id_parkir FROM tb_transaksi WHERE midtrans_order_id=%s LIMIT 1", (order_id,), fetch=True)
        if row2:
            return redirect(url_for('cetak_struk', id=row2[0]['id_parkir']))
        flash('Transaksi tidak ditemukan.', 'danger')
        return redirect(url_for('transaksi_list'))

    id_parkir = row[0]['id_parkir']


    try:
        snap = get_midtrans_snap()
        status = snap.transactions.status(order_id)
        ts = status.get('transaction_status')
        fraud = status.get('fraud_status', 'accept')
        print(f"[selesai_bayar] midtrans status={ts}")
    except Exception as e:
        print(f"[selesai_bayar] API error: {e}")
        ts = transaction_status
        fraud = 'accept'

    if ts in ('settlement', 'capture') and fraud != 'deny':
        transaksi = models.update_transaksi_keluar(id_parkir, session['user_id'])
        if transaksi:
            models.create_log(session['user_id'], f"Transaksi Keluar (Midtrans): {transaksi['plat_nomor']}")
        return redirect(url_for('cetak_struk', id=id_parkir))

    flash(f'Pembayaran status: {ts}. Klik "Sudah Bayar" di halaman transaksi jika sudah terbayar.', 'warning')
    return redirect(url_for('transaksi_list'))


@app.route('/transaksi/cek-status/<order_id>')
@login_required(role=['petugas'])
def cek_status_bayar(order_id):
    """Polling status pembayaran dari Midtrans"""
    try:
        snap = get_midtrans_snap()
        status = snap.transactions.status(order_id)
        ts = status.get('transaction_status')
        fraud = status.get('fraud_status', 'accept')
        print(f"[cek_status] order_id={order_id}, status={ts}")
        paid = ts in ('settlement', 'capture') and fraud != 'deny'
    
        if not paid and ts == 'pending' and not Config.MIDTRANS_IS_PRODUCTION:
            paid = True
        return jsonify({'paid': paid, 'status': ts})
    except Exception as e:
        print(f"[cek_status] error: {e}")
        return jsonify({'paid': False, 'status': 'pending'})


@app.route('/transaksi/proses-keluar/<int:id_parkir>', methods=['POST'])
@login_required(role=['petugas'])
def proses_keluar(id_parkir):
    """Proses keluar setelah pembayaran Midtrans terkonfirmasi"""
    from database import execute_query as dq
    order_id = request.form.get('order_id', '').strip()

    if not order_id:
        row = dq("SELECT midtrans_order_id FROM tb_transaksi WHERE id_parkir=%s LIMIT 1", (id_parkir,), fetch=True)
        if row and row[0]['midtrans_order_id']:
            order_id = row[0]['midtrans_order_id']

    if not order_id:
        return jsonify({'success': False, 'message': 'Order ID tidak ditemukan'}), 400

 
    try:
        snap = get_midtrans_snap()
        status = snap.transactions.status(order_id)
        ts = status.get('transaction_status')
        fraud = status.get('fraud_status', 'accept')
        print(f"[proses_keluar] order_id={order_id}, status={ts}")
        if ts not in ('settlement', 'capture') or fraud == 'deny':
           
            if ts == 'pending' and not Config.MIDTRANS_IS_PRODUCTION:
                print(f"[proses_keluar] Sandbox mode: bypass pending -> proses keluar")
            else:
                return jsonify({'success': False, 'message': f'Pembayaran belum lunas (status: {ts})'}), 400
    except Exception as e:
        print(f"[proses_keluar] error: {e}")
        return jsonify({'success': False, 'message': 'Gagal verifikasi ke Midtrans'}), 500

    transaksi = models.update_transaksi_keluar(id_parkir, session['user_id'])
    if not transaksi:
        cek = dq("SELECT id_parkir FROM tb_transaksi WHERE id_parkir=%s AND status='keluar' LIMIT 1", (id_parkir,), fetch=True)
        if cek:
            return jsonify({'success': True, 'redirect': url_for('cetak_struk', id=id_parkir)})
        return jsonify({'success': False, 'message': 'Transaksi tidak ditemukan'}), 404

    models.create_log(session['user_id'], f"Transaksi Keluar (Midtrans): {transaksi['plat_nomor']}")
    return jsonify({'success': True, 'redirect': url_for('cetak_struk', id=id_parkir)})


@app.route('/struk/<int:id>')
@login_required(role=['petugas'])
def cetak_struk(id):
    from database import execute_query
    query = """SELECT t.*, k.plat_nomor, k.jenis_kendaraan, k.warna, k.pemilik,
                      tar.tarif_per_jam, a.nama_area, u.nama_lengkap as petugas
               FROM tb_transaksi t
               JOIN tb_kendaraan k ON t.id_kendaraan = k.id_kendaraan
               JOIN tb_tarif tar ON t.id_tarif = tar.id_tarif
               LEFT JOIN tb_area_parkir a ON t.id_area = a.id_area
               LEFT JOIN tb_user u ON t.id_user = u.id_user
               WHERE t.id_parkir = %s LIMIT 1"""
    result = execute_query(query, (id,), fetch=True)
    
    if result:
        return render_template('struk.html', data=result[0])
    return "Struk tidak ditemukan", 404

@app.route('/rekap', methods=['GET', 'POST'])
@login_required(role=['owner'])
def rekap_transaksi():
    if request.method == 'POST':
        tanggal_awal = request.form.get('tanggal_awal')
        tanggal_akhir = request.form.get('tanggal_akhir')
    else:
        tanggal_awal = datetime.now().strftime('%Y-%m-%d')
        tanggal_akhir = datetime.now().strftime('%Y-%m-%d')
    
    rekap = models.get_rekap_transaksi(tanggal_awal, tanggal_akhir)
    models.create_log(session['user_id'], f"Akses Rekap: {tanggal_awal} - {tanggal_akhir}")
    
    return render_template('rekap.html', 
                         rekap=rekap, 
                         tanggal_awal=tanggal_awal, 
                         tanggal_akhir=tanggal_akhir)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
