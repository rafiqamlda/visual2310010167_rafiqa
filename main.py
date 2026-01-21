import sys
import mysql.connector
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox, QTableWidgetItem
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QDate, QFile


class Main(QMainWindow):

    def __init__(self):
        super().__init__()

        # LOAD UI
        file = QFile("form.ui")
        file.open(QFile.ReadOnly)

        loader = QUiLoader()
        self.ui = loader.load(file)

        file.close()

        self.setCentralWidget(self.ui)

        from PySide6.QtWidgets import QHeaderView

        tables = [
            self.ui.tableWidget,
            self.ui.tableWidget_2,
            self.ui.tableWidget_3,
            self.ui.tableWidget_4,
            self.ui.tableWidget_5
        ]

        for t in tables:
            t.horizontalHeader().setStretchLastSection(True)
            t.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        #style ui
        self.setStyleSheet("""
        QMainWindow{
            background:#fdf1f6;
        }

        /* GROUPBOX */
        QGroupBox{
            border:2px solid #f7b7d2;
            border-radius:12px;
            margin-top:15px;
            font-weight:bold;
        }
        QGroupBox:title{
            subcontrol-origin: margin;
            left:12px;
            padding:0 8px;
            color:#b23a6f;
        }

        /* INPUT */
        QLineEdit, QComboBox, QDateEdit{
            border:1px solid #f3aac8;
            border-radius:8px;
            padding:6px;
            background:white;
        }
        QLineEdit:focus{
            border:2px solid #f48fb1;
        }

        /* BUTTON */
        QPushButton{
            background:#f48fb1;
            color:white;
            border:none;
            border-radius:10px;
            padding:6px 12px;
            font-weight:bold;
        }
        QPushButton:hover{
            background:#ec6fa3;
        }
        QPushButton:pressed{
            background:#d95b8c;
        }

        /* TABLE */
        QTableWidget{
            background:white;
            border-radius:10px;
        }
        QHeaderView::section{
            background:#f7b7d2;
            color:white;
            padding:5px;
            border:none;
        }
        """)

        # CONNECT DB
        self.konek_db()

        # EVENT ADMIN
        self.ui.simpan_admin.clicked.connect(self.simpan_admin)
        self.ui.ubah_admin.clicked.connect(self.ubah_admin)
        self.ui.hapus_admin.clicked.connect(self.hapus_admin)
        self.ui.tableWidget.cellClicked.connect(self.klik_tabel)





        # EVENT NAHKODA
        self.ui.simpan_nahkoda.clicked.connect(self.simpan_nahkoda)
        self.ui.ubah_nahkoda.clicked.connect(self.ubah_nahkoda)
        self.ui.hapus_nahkoda.clicked.connect(self.hapus_nahkoda)
        self.ui.tableWidget_2.cellClicked.connect(self.klik_tabel_nahkoda)



        # EVENT ALAT TANGKAP
        self.ui.simpan_alat.clicked.connect(self.simpan_alat)
        self.ui.ubah_alat.clicked.connect(self.ubah_alat)
        self.ui.hapus_alat.clicked.connect(self.hapus_alat)
        self.ui.tableWidget_3.cellClicked.connect(self.klik_tabel_alat)


        # EVENT KAPAL
        self.ui.simpan_kapal.clicked.connect(self.simpan_kapal)
        self.ui.ubah_kapal.clicked.connect(self.ubah_kapal)
        self.ui.hapus_kapal.clicked.connect(self.hapus_kapal)
        self.ui.tableWidget_4.cellClicked.connect(self.klik_tabel_kapal)



        # EVENT BERANGKAT
        self.ui.simpan_berangkat.clicked.connect(self.simpan_berangkat)
        self.ui.ubah_berangkat.clicked.connect(self.ubah_berangkat)
        self.ui.hapus_berangkat.clicked.connect(self.hapus_berangkat)
        self.ui.tableWidget_5.cellClicked.connect(self.klik_tabel_berangkat)


        # LOAD ALL TABLES
        self.load_admin()
        self.load_nahkoda()
        self.load_alat()
        self.load_kapal()
        self.load_berangkat()

        # LOAD COMBOBOX
        self.load_combo()
        self.load_admin_combobox()

    # ===================================================================================
    # DATABASE CONNECT
    # ===================================================================================
    def konek_db(self):
        self.db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="dbvisual13_2310010167"
        )
        self.cur = self.db.cursor()

    # ===================================================================================
    # HELPER
    # ===================================================================================
    def item(self, text):
        return QTableWidgetItem(str(text))

    # ===================================================================================
    # LOAD COMBOBOX
    # ===================================================================================
    def load_combo(self):
        # Nahkoda
        self.ui.comboBox.clear()
        self.cur.execute("SELECT id_nahkoda, nama_nahkoda FROM nahkoda")
        for id, nama in self.cur.fetchall():
            self.ui.comboBox.addItem(nama, id)

        # Alat Tangkap
        self.ui.comboBox_2.clear()
        self.cur.execute("SELECT id_alat, nama_alat FROM alat_tangkap")
        for id, nama in self.cur.fetchall():
            self.ui.comboBox_2.addItem(nama, id)

    def load_admin_combobox(self):
        # Admin
        self.ui.comboBox_3.clear()
        self.ui.comboBox_5.clear()

        self.cur.execute("SELECT id_admin, nama_admin FROM admin")
        data = self.cur.fetchall()

        for id_admin, nama in data:
                self.ui.comboBox_3.addItem(nama, int(id_admin))
                self.ui.comboBox_5.addItem(nama, int(id_admin))

        # Kapal
        self.ui.comboBox_4.clear()
        self.cur.execute("SELECT id_kapal, nama_kapal FROM kapal")
        for id, nama in self.cur.fetchall():
            self.ui.comboBox_4.addItem(nama, id)

    # ===================================================================================
    # ADMIN CRUD
    # ===================================================================================
    def load_admin(self):
        self.cur.execute("SELECT * FROM admin")
        data = self.cur.fetchall()
        tbl = self.ui.tableWidget
        tbl.setRowCount(len(data))
        tbl.setColumnCount(2)
        tbl.setHorizontalHeaderLabels(["ID", "Nama"])

        for r, row in enumerate(data):
            tbl.setItem(r, 0, self.item(row[0]))
            tbl.setItem(r, 1, self.item(row[1]))


    def simpan_admin(self):
        nama = self.ui.lineEdit.text()
        self.cur.execute("INSERT INTO admin(nama_admin) VALUES (%s)", (nama,))
        self.db.commit()
        self.load_admin()
        self.load_combo()
        self.reset_form_admin()
        self.load_admin_combobox()





    def ubah_admin(self):
        id = self.ui.lineEdit_3.text().strip()
        nama = self.ui.lineEdit.text().strip()

        if id == "" or nama == "":
            print("Data belum lengkap")
            return

        self.cur.execute(
            "UPDATE admin SET nama_admin=%s WHERE id_admin=%s",
            (nama, id)
        )
        self.db.commit()
        self.load_admin()
        self.load_combo()
        self.reset_form_admin()
        self.load_admin_combobox()


    def klik_tabel(self):
        row = self.ui.tableWidget.currentRow()

        self.ui.lineEdit_3.setText(
            self.ui.tableWidget.item(row,0).text()
        )
        self.ui.lineEdit.setText(
            self.ui.tableWidget.item(row,1).text()
        )




    def hapus_admin(self):
        id = self.ui.lineEdit_3.text()
        self.cur.execute("DELETE FROM admin WHERE id_admin=%s", (id,))
        self.db.commit()
        self.load_admin()
        self.load_combo()
        self.reset_form_admin()
        self.load_admin_combobox()


    def reset_form_admin(self):
        self.ui.lineEdit_3.clear()
        self.ui.lineEdit.clear()



    # ===================================================================================
    # NAHKODA CRUD
    # ===================================================================================
    def load_nahkoda(self):
        self.cur.execute("SELECT * FROM nahkoda")
        data = self.cur.fetchall()
        tbl = self.ui.tableWidget_2
        tbl.setRowCount(len(data))
        tbl.setColumnCount(2)
        tbl.setHorizontalHeaderLabels(["ID", "Nama"])

        for r, d in enumerate(data):
            tbl.setItem(r, 0, self.item(d[0]))
            tbl.setItem(r, 1, self.item(d[1]))

    def simpan_nahkoda(self):
        nama = self.ui.lineEdit_6.text()
        self.cur.execute("INSERT INTO nahkoda(nama_nahkoda) VALUES (%s)", (nama,))
        self.db.commit()
        self.load_nahkoda()
        self.load_combo()
        self.reset_form_nahkoda()

    def ubah_nahkoda(self):
        id = self.ui.lineEdit_5.text()
        nama = self.ui.lineEdit_6.text()
        self.cur.execute("UPDATE nahkoda SET nama_nahkoda=%s WHERE id_nahkoda=%s",
                         (nama, id))
        self.db.commit()
        self.load_nahkoda()
        self.load_combo()
        self.reset_form_nahkoda()

    def klik_tabel_nahkoda(self):
        row = self.ui.tableWidget_2.currentRow()


        self.ui.lineEdit_5.setText(
            self.ui.tableWidget_2.item(row,0).text()
        )
        self.ui.lineEdit_6.setText(
            self.ui.tableWidget_2.item(row,1).text()
        )


    def hapus_nahkoda(self):
        id = self.ui.lineEdit_5.text()
        self.cur.execute("DELETE FROM nahkoda WHERE id_nahkoda=%s", (id,))
        self.db.commit()
        self.load_nahkoda()
        self.load_combo()
        self.reset_form_nahkoda()

    def reset_form_nahkoda(self):
        self.ui.lineEdit_5.clear()
        self.ui.lineEdit_6.clear()




    # ===================================================================================
    # ALAT TANGKAP CRUD
    # ===================================================================================
    def load_alat(self):
        self.cur.execute("SELECT * FROM alat_tangkap")
        data = self.cur.fetchall()
        tbl = self.ui.tableWidget_3
        tbl.setRowCount(len(data))
        tbl.setColumnCount(2)
        tbl.setHorizontalHeaderLabels(["ID", "Nama Alat"])

        for r, d in enumerate(data):
            tbl.setItem(r, 0, self.item(d[0]))
            tbl.setItem(r, 1, self.item(d[1]))

    def simpan_alat(self):
        nama = self.ui.lineEdit_7.text()
        self.cur.execute("INSERT INTO alat_tangkap(nama_alat) VALUES (%s)", (nama,))
        self.db.commit()
        self.load_alat()
        self.load_combo()
        self.reset_form_alat()

    def ubah_alat(self):
        id = self.ui.lineEdit_4.text()
        nama = self.ui.lineEdit_7.text()
        self.cur.execute("UPDATE alat_tangkap SET nama_alat=%s WHERE id_alat=%s", (nama, id))
        self.db.commit()
        self.load_alat()
        self.load_combo()
        self.reset_form_alat()

    def klik_tabel_alat(self):
        row = self.ui.tableWidget_3.currentRow()


        self.ui.lineEdit_4.setText(
            self.ui.tableWidget_3.item(row,0).text()
        )
        self.ui.lineEdit_7.setText(
            self.ui.tableWidget_3.item(row,1).text()
        )

    def hapus_alat(self):
        id = self.ui.lineEdit_4.text()
        self.cur.execute("DELETE FROM alat_tangkap WHERE id_alat=%s", (id,))
        self.db.commit()
        self.load_alat()
        self.load_combo()
        self.reset_form_alat()

    def reset_form_alat(self):
        self.ui.lineEdit_4.clear()
        self.ui.lineEdit_7.clear()


           # ===================================================================================
           # KAPAL CRUD
           # ===================================================================================
    def load_kapal(self):
        self.cur.execute("""
            SELECT k.id_kapal, k.nama_kapal, n.nama_nahkoda, a.nama_alat, ad.nama_admin
            FROM kapal k
            LEFT JOIN nahkoda n ON k.id_nahkoda=n.id_nahkoda
            LEFT JOIN alat_tangkap a ON k.id_alat=a.id_alat
            LEFT JOIN admin ad ON k.admin_input=ad.id_admin
        """)
        data = self.cur.fetchall()
        tbl = self.ui.tableWidget_4
        tbl.setRowCount(len(data))
        tbl.setColumnCount(5)
        tbl.setHorizontalHeaderLabels(["ID", "Nama Kapal", "Nahkoda", "Alat", "Admin"])

        for r, d in enumerate(data):
            for c, val in enumerate(d):
                tbl.setItem(r, c, self.item(val))

    def simpan_kapal(self):
        nama = self.ui.lineEdit_9.text()
        nahkoda = self.ui.comboBox.currentData()
        alat = self.ui.comboBox_2.currentData()
        admin = self.ui.comboBox_3.currentData()

        self.cur.execute("""
            INSERT INTO kapal(nama_kapal, id_nahkoda, id_alat, admin_input)
            VALUES (%s,%s,%s,%s)
        """, (nama, nahkoda, alat, admin))

        self.db.commit()
        self.load_kapal()
        self.load_combo()
        self.reset_form_kapal()

    def ubah_kapal(self):
        id = self.ui.lineEdit_8.text()
        nama = self.ui.lineEdit_9.text()
        nahkoda = self.ui.comboBox.currentData()
        alat = self.ui.comboBox_2.currentData()
        admin = self.ui.comboBox_3.currentData()

        self.cur.execute("""
            UPDATE kapal SET nama_kapal=%s, id_nahkoda=%s, id_alat=%s, admin_input=%s
            WHERE id_kapal=%s
        """, (nama, nahkoda, alat, admin, id))

        self.db.commit()
        self.load_kapal()
        self.load_combo()
        self.reset_form_kapal()

    def klik_tabel_kapal(self):
        row = self.ui.tableWidget_4.currentRow()

        id = self.ui.tableWidget_4.item(row, 0).text()
        nama = self.ui.tableWidget_4.item(row, 1).text()
        nahkoda = self.ui.tableWidget_4.item(row, 2).text()
        alat = self.ui.tableWidget_4.item(row, 3).text()
        admin = self.ui.tableWidget_4.item(row, 4).text()

        self.ui.lineEdit_8.setText(id)
        self.ui.lineEdit_9.setText(nama)

        self.ui.comboBox.setCurrentText(nahkoda)
        self.ui.comboBox_2.setCurrentText(alat)
        self.ui.comboBox_3.setCurrentText(admin)


    def hapus_kapal(self):
        id = self.ui.lineEdit_8.text()
        self.cur.execute("DELETE FROM kapal WHERE id_kapal=%s", (id,))
        self.db.commit()
        self.load_kapal()
        self.load_combo()
        self.reset_form_kapal()


    def reset_form_kapal(self):
        self.ui.lineEdit_9.clear()
        self.ui.lineEdit_8.clear()

        self.ui.comboBox.setCurrentIndex(0)
        self.ui.comboBox_2.setCurrentIndex(0)
        self.ui.comboBox_3.setCurrentIndex(0)





           # ===================================================================================
           # BERANGKAT CRUD
           # ===================================================================================
    def load_berangkat(self):
        self.cur.execute("""
            SELECT
                b.id_berangkat,
                k.nama_kapal,
                b.tanggal_berangkat,
                b.tujuan,
                a.nama_admin
            FROM berangkat b
            LEFT JOIN kapal k ON b.id_kapal=k.id_kapal
            LEFT JOIN admin a ON b.id_admin=a.id_admin
        """)
        data = self.cur.fetchall()
        tbl = self.ui.tableWidget_5
        tbl.setRowCount(len(data))
        tbl.setColumnCount(5)
        tbl.setHorizontalHeaderLabels(["ID", "Kapal", "Tanggal", "Tujuan", "Admin"])

        for r, d in enumerate(data):
            for c, val in enumerate(d):
                tbl.setItem(r, c, self.item(val))

    def simpan_berangkat(self):
        kapal = self.ui.comboBox_4.currentData()
        tanggal = self.ui.dateEdit.date().toString("yyyy-MM-dd")
        tujuan = self.ui.lineEdit_12.text()
        admin = self.ui.comboBox_5.currentData()

        print("ADMIN TERKIRIM:", admin, type(admin))

        self.cur.execute("""
            INSERT INTO berangkat(id_kapal, tanggal_berangkat, tujuan, id_admin)
            VALUES (%s,%s,%s,%s)
        """, (kapal, tanggal, tujuan, admin))

        self.db.commit()
        self.load_berangkat()

    def ubah_berangkat(self):
        id = self.ui.lineEdit_10.text()
        kapal = self.ui.comboBox_4.currentData()
        tanggal = self.ui.dateEdit.date().toString("yyyy-MM-dd")
        tujuan = self.ui.lineEdit_12.text()
        admin = self.ui.comboBox_5.currentData()

        self.cur.execute("""
            UPDATE berangkat
            SET id_kapal=%s, tanggal_berangkat=%s, tujuan=%s, id_admin=%s
            WHERE id_berangkat=%s
        """, (kapal, tanggal, tujuan, admin, id))

        self.db.commit()
        self.load_berangkat()
        self.reset_form_berangkat()

    def hapus_berangkat(self):
        id = self.ui.lineEdit_10.text()
        self.cur.execute("DELETE FROM berangkat WHERE id_berangkat=%s", (id,))
        self.db.commit()
        self.load_berangkat()
        self.reset_form_berangkat()

    def klik_tabel_berangkat(self):
        row = self.ui.tableWidget_5.currentRow()

        id = self.ui.tableWidget_5.item(row, 0).text()
        nama = self.ui.tableWidget_5.item(row, 1).text()
        tanggal = self.ui.tableWidget_5.item(row, 2).text()
        tujuan = self.ui.tableWidget_5.item(row, 3).text()
        admin = self.ui.tableWidget_5.item(row, 4).text()

        self.ui.lineEdit_10.setText(id)
        self.ui.lineEdit_12.setText(tujuan)

        self.ui.dateEdit.setDate(QDate.fromString(tanggal, "yyyy-MM-dd"))
        self.ui.comboBox_4.setCurrentText(nama)
        self.ui.comboBox_5.setCurrentText(admin)


    def reset_form_berangkat(self):
        self.ui.lineEdit_10.clear()
        self.ui.lineEdit_12.clear()

        self.ui.dateEdit.setDate(QDate.currentDate())
        self.ui.comboBox_4.setCurrentIndex(0)
        self.ui.comboBox_5.setCurrentIndex(0)




       # ===================================================================================
       # RUN APP
       # ===================================================================================
if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = Main()
    w.show()
    sys.exit(app.exec())
