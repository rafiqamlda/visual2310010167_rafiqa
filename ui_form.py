# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QGridLayout,
    QGroupBox, QHeaderView, QLabel, QLineEdit,
    QMainWindow, QMenu, QMenuBar, QPushButton,
    QSizePolicy, QStatusBar, QTableWidget, QTableWidgetItem,
    QWidget)

class Ui_main(object):
    def setupUi(self, main):
        if not main.objectName():
            main.setObjectName(u"main")
        main.resize(1064, 600)
        self.centralwidget = QWidget(main)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.groupBox = QGroupBox(self.centralwidget)
        self.groupBox.setObjectName(u"groupBox")
        self.gridLayout_2 = QGridLayout(self.groupBox)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.label = QLabel(self.groupBox)
        self.label.setObjectName(u"label")

        self.gridLayout_2.addWidget(self.label, 0, 0, 1, 2)

        self.lineEdit_3 = QLineEdit(self.groupBox)
        self.lineEdit_3.setObjectName(u"lineEdit_3")

        self.gridLayout_2.addWidget(self.lineEdit_3, 0, 2, 1, 2)

        self.label_2 = QLabel(self.groupBox)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout_2.addWidget(self.label_2, 1, 0, 1, 2)

        self.lineEdit = QLineEdit(self.groupBox)
        self.lineEdit.setObjectName(u"lineEdit")

        self.gridLayout_2.addWidget(self.lineEdit, 1, 2, 1, 2)

        self.tableWidget = QTableWidget(self.groupBox)
        if (self.tableWidget.columnCount() < 2):
            self.tableWidget.setColumnCount(2)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        self.tableWidget.setObjectName(u"tableWidget")

        self.gridLayout_2.addWidget(self.tableWidget, 2, 0, 1, 4)

        self.simpan_admin = QPushButton(self.groupBox)
        self.simpan_admin.setObjectName(u"simpan_admin")

        self.gridLayout_2.addWidget(self.simpan_admin, 3, 0, 1, 1)

        self.ubah_admin = QPushButton(self.groupBox)
        self.ubah_admin.setObjectName(u"ubah_admin")

        self.gridLayout_2.addWidget(self.ubah_admin, 3, 1, 1, 2)

        self.hapus_admin = QPushButton(self.groupBox)
        self.hapus_admin.setObjectName(u"hapus_admin")

        self.gridLayout_2.addWidget(self.hapus_admin, 3, 3, 1, 1)


        self.gridLayout.addWidget(self.groupBox, 0, 0, 1, 1)

        self.groupBox_3 = QGroupBox(self.centralwidget)
        self.groupBox_3.setObjectName(u"groupBox_3")
        self.gridLayout_3 = QGridLayout(self.groupBox_3)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.label_3 = QLabel(self.groupBox_3)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout_3.addWidget(self.label_3, 0, 0, 1, 2)

        self.lineEdit_5 = QLineEdit(self.groupBox_3)
        self.lineEdit_5.setObjectName(u"lineEdit_5")

        self.gridLayout_3.addWidget(self.lineEdit_5, 0, 2, 1, 2)

        self.label_4 = QLabel(self.groupBox_3)
        self.label_4.setObjectName(u"label_4")

        self.gridLayout_3.addWidget(self.label_4, 1, 0, 1, 2)

        self.lineEdit_6 = QLineEdit(self.groupBox_3)
        self.lineEdit_6.setObjectName(u"lineEdit_6")

        self.gridLayout_3.addWidget(self.lineEdit_6, 1, 2, 1, 2)

        self.tableWidget_2 = QTableWidget(self.groupBox_3)
        if (self.tableWidget_2.columnCount() < 2):
            self.tableWidget_2.setColumnCount(2)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableWidget_2.setHorizontalHeaderItem(0, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableWidget_2.setHorizontalHeaderItem(1, __qtablewidgetitem3)
        self.tableWidget_2.setObjectName(u"tableWidget_2")

        self.gridLayout_3.addWidget(self.tableWidget_2, 2, 0, 1, 4)

        self.simpan_nahkoda = QPushButton(self.groupBox_3)
        self.simpan_nahkoda.setObjectName(u"simpan_nahkoda")

        self.gridLayout_3.addWidget(self.simpan_nahkoda, 3, 0, 1, 1)

        self.ubah_nahkoda = QPushButton(self.groupBox_3)
        self.ubah_nahkoda.setObjectName(u"ubah_nahkoda")

        self.gridLayout_3.addWidget(self.ubah_nahkoda, 3, 1, 1, 2)

        self.hapus_nahkoda = QPushButton(self.groupBox_3)
        self.hapus_nahkoda.setObjectName(u"hapus_nahkoda")

        self.gridLayout_3.addWidget(self.hapus_nahkoda, 3, 3, 1, 1)


        self.gridLayout.addWidget(self.groupBox_3, 0, 1, 1, 1)

        self.groupBox_4 = QGroupBox(self.centralwidget)
        self.groupBox_4.setObjectName(u"groupBox_4")
        self.gridLayout_5 = QGridLayout(self.groupBox_4)
        self.gridLayout_5.setObjectName(u"gridLayout_5")
        self.label_7 = QLabel(self.groupBox_4)
        self.label_7.setObjectName(u"label_7")

        self.gridLayout_5.addWidget(self.label_7, 0, 0, 1, 1)

        self.lineEdit_8 = QLineEdit(self.groupBox_4)
        self.lineEdit_8.setObjectName(u"lineEdit_8")

        self.gridLayout_5.addWidget(self.lineEdit_8, 0, 2, 1, 2)

        self.label_8 = QLabel(self.groupBox_4)
        self.label_8.setObjectName(u"label_8")

        self.gridLayout_5.addWidget(self.label_8, 1, 0, 1, 1)

        self.lineEdit_9 = QLineEdit(self.groupBox_4)
        self.lineEdit_9.setObjectName(u"lineEdit_9")

        self.gridLayout_5.addWidget(self.lineEdit_9, 1, 2, 1, 2)

        self.label_9 = QLabel(self.groupBox_4)
        self.label_9.setObjectName(u"label_9")

        self.gridLayout_5.addWidget(self.label_9, 2, 0, 1, 1)

        self.comboBox = QComboBox(self.groupBox_4)
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.setObjectName(u"comboBox")

        self.gridLayout_5.addWidget(self.comboBox, 2, 2, 1, 2)

        self.label_10 = QLabel(self.groupBox_4)
        self.label_10.setObjectName(u"label_10")

        self.gridLayout_5.addWidget(self.label_10, 3, 0, 1, 2)

        self.comboBox_2 = QComboBox(self.groupBox_4)
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.setObjectName(u"comboBox_2")

        self.gridLayout_5.addWidget(self.comboBox_2, 3, 2, 1, 2)

        self.label_11 = QLabel(self.groupBox_4)
        self.label_11.setObjectName(u"label_11")

        self.gridLayout_5.addWidget(self.label_11, 4, 0, 1, 2)

        self.comboBox_3 = QComboBox(self.groupBox_4)
        self.comboBox_3.setObjectName(u"comboBox_3")

        self.gridLayout_5.addWidget(self.comboBox_3, 4, 2, 1, 2)

        self.tableWidget_4 = QTableWidget(self.groupBox_4)
        if (self.tableWidget_4.columnCount() < 5):
            self.tableWidget_4.setColumnCount(5)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tableWidget_4.setHorizontalHeaderItem(0, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tableWidget_4.setHorizontalHeaderItem(1, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.tableWidget_4.setHorizontalHeaderItem(2, __qtablewidgetitem6)
        __qtablewidgetitem7 = QTableWidgetItem()
        self.tableWidget_4.setHorizontalHeaderItem(3, __qtablewidgetitem7)
        __qtablewidgetitem8 = QTableWidgetItem()
        self.tableWidget_4.setHorizontalHeaderItem(4, __qtablewidgetitem8)
        self.tableWidget_4.setObjectName(u"tableWidget_4")

        self.gridLayout_5.addWidget(self.tableWidget_4, 5, 0, 1, 4)

        self.simpan_kapal = QPushButton(self.groupBox_4)
        self.simpan_kapal.setObjectName(u"simpan_kapal")

        self.gridLayout_5.addWidget(self.simpan_kapal, 6, 0, 1, 1)

        self.ubah_kapal = QPushButton(self.groupBox_4)
        self.ubah_kapal.setObjectName(u"ubah_kapal")

        self.gridLayout_5.addWidget(self.ubah_kapal, 6, 1, 1, 2)

        self.hapus_kapal = QPushButton(self.groupBox_4)
        self.hapus_kapal.setObjectName(u"hapus_kapal")

        self.gridLayout_5.addWidget(self.hapus_kapal, 6, 3, 1, 1)


        self.gridLayout.addWidget(self.groupBox_4, 0, 3, 2, 1)

        self.groupBox_2 = QGroupBox(self.centralwidget)
        self.groupBox_2.setObjectName(u"groupBox_2")
        self.gridLayout_6 = QGridLayout(self.groupBox_2)
        self.gridLayout_6.setObjectName(u"gridLayout_6")
        self.label_5 = QLabel(self.groupBox_2)
        self.label_5.setObjectName(u"label_5")

        self.gridLayout_6.addWidget(self.label_5, 0, 0, 1, 1)

        self.lineEdit_4 = QLineEdit(self.groupBox_2)
        self.lineEdit_4.setObjectName(u"lineEdit_4")

        self.gridLayout_6.addWidget(self.lineEdit_4, 0, 2, 1, 2)

        self.label_6 = QLabel(self.groupBox_2)
        self.label_6.setObjectName(u"label_6")

        self.gridLayout_6.addWidget(self.label_6, 1, 0, 1, 2)

        self.lineEdit_7 = QLineEdit(self.groupBox_2)
        self.lineEdit_7.setObjectName(u"lineEdit_7")

        self.gridLayout_6.addWidget(self.lineEdit_7, 1, 2, 1, 2)

        self.simpan_alat = QPushButton(self.groupBox_2)
        self.simpan_alat.setObjectName(u"simpan_alat")

        self.gridLayout_6.addWidget(self.simpan_alat, 3, 0, 1, 1)

        self.ubah_alat = QPushButton(self.groupBox_2)
        self.ubah_alat.setObjectName(u"ubah_alat")

        self.gridLayout_6.addWidget(self.ubah_alat, 3, 1, 1, 2)

        self.hapus_alat = QPushButton(self.groupBox_2)
        self.hapus_alat.setObjectName(u"hapus_alat")

        self.gridLayout_6.addWidget(self.hapus_alat, 3, 3, 1, 1)

        self.tableWidget_3 = QTableWidget(self.groupBox_2)
        if (self.tableWidget_3.columnCount() < 2):
            self.tableWidget_3.setColumnCount(2)
        __qtablewidgetitem9 = QTableWidgetItem()
        self.tableWidget_3.setHorizontalHeaderItem(0, __qtablewidgetitem9)
        __qtablewidgetitem10 = QTableWidgetItem()
        self.tableWidget_3.setHorizontalHeaderItem(1, __qtablewidgetitem10)
        self.tableWidget_3.setObjectName(u"tableWidget_3")

        self.gridLayout_6.addWidget(self.tableWidget_3, 2, 0, 1, 4)


        self.gridLayout.addWidget(self.groupBox_2, 1, 0, 1, 1)

        self.groupBox_5 = QGroupBox(self.centralwidget)
        self.groupBox_5.setObjectName(u"groupBox_5")
        self.gridLayout_4 = QGridLayout(self.groupBox_5)
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.tableWidget_5 = QTableWidget(self.groupBox_5)
        self.tableWidget_5.setObjectName(u"tableWidget_5")

        self.gridLayout_4.addWidget(self.tableWidget_5, 5, 0, 1, 4)

        self.lineEdit_10 = QLineEdit(self.groupBox_5)
        self.lineEdit_10.setObjectName(u"lineEdit_10")

        self.gridLayout_4.addWidget(self.lineEdit_10, 0, 2, 1, 2)

        self.label_12 = QLabel(self.groupBox_5)
        self.label_12.setObjectName(u"label_12")

        self.gridLayout_4.addWidget(self.label_12, 0, 0, 1, 2)

        self.comboBox_4 = QComboBox(self.groupBox_5)
        self.comboBox_4.setObjectName(u"comboBox_4")

        self.gridLayout_4.addWidget(self.comboBox_4, 1, 2, 1, 2)

        self.ubah_berangkat = QPushButton(self.groupBox_5)
        self.ubah_berangkat.setObjectName(u"ubah_berangkat")

        self.gridLayout_4.addWidget(self.ubah_berangkat, 6, 1, 1, 2)

        self.label_15 = QLabel(self.groupBox_5)
        self.label_15.setObjectName(u"label_15")

        self.gridLayout_4.addWidget(self.label_15, 1, 0, 1, 2)

        self.lineEdit_12 = QLineEdit(self.groupBox_5)
        self.lineEdit_12.setObjectName(u"lineEdit_12")

        self.gridLayout_4.addWidget(self.lineEdit_12, 3, 2, 1, 2)

        self.dateEdit = QDateEdit(self.groupBox_5)
        self.dateEdit.setObjectName(u"dateEdit")

        self.gridLayout_4.addWidget(self.dateEdit, 2, 2, 1, 2)

        self.label_14 = QLabel(self.groupBox_5)
        self.label_14.setObjectName(u"label_14")

        self.gridLayout_4.addWidget(self.label_14, 4, 0, 1, 2)

        self.comboBox_5 = QComboBox(self.groupBox_5)
        self.comboBox_5.setObjectName(u"comboBox_5")

        self.gridLayout_4.addWidget(self.comboBox_5, 4, 2, 1, 2)

        self.simpan_berangkat = QPushButton(self.groupBox_5)
        self.simpan_berangkat.setObjectName(u"simpan_berangkat")

        self.gridLayout_4.addWidget(self.simpan_berangkat, 6, 0, 1, 1)

        self.hapus_berangkat = QPushButton(self.groupBox_5)
        self.hapus_berangkat.setObjectName(u"hapus_berangkat")

        self.gridLayout_4.addWidget(self.hapus_berangkat, 6, 3, 1, 1)

        self.label_16 = QLabel(self.groupBox_5)
        self.label_16.setObjectName(u"label_16")

        self.gridLayout_4.addWidget(self.label_16, 2, 0, 1, 2)

        self.label_13 = QLabel(self.groupBox_5)
        self.label_13.setObjectName(u"label_13")

        self.gridLayout_4.addWidget(self.label_13, 3, 0, 1, 2)


        self.gridLayout.addWidget(self.groupBox_5, 1, 1, 1, 1)

        main.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(main)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1064, 22))
        self.menuFish_it = QMenu(self.menubar)
        self.menuFish_it.setObjectName(u"menuFish_it")
        main.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(main)
        self.statusbar.setObjectName(u"statusbar")
        main.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuFish_it.menuAction())
        self.menuFish_it.addSeparator()

        self.retranslateUi(main)

        QMetaObject.connectSlotsByName(main)
    # setupUi

    def retranslateUi(self, main):
        main.setWindowTitle(QCoreApplication.translate("main", u"main", None))
        self.groupBox.setTitle(QCoreApplication.translate("main", u"Admin", None))
        self.label.setText(QCoreApplication.translate("main", u"id_admin", None))
        self.label_2.setText(QCoreApplication.translate("main", u"nama_admin", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("main", u"id_admin", None));
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("main", u"nama_admin", None));
        self.simpan_admin.setText(QCoreApplication.translate("main", u"Simpan", None))
        self.ubah_admin.setText(QCoreApplication.translate("main", u"Ubah", None))
        self.hapus_admin.setText(QCoreApplication.translate("main", u"Hapus", None))
        self.groupBox_3.setTitle(QCoreApplication.translate("main", u"Nahkoda", None))
        self.label_3.setText(QCoreApplication.translate("main", u"id_nahkoda", None))
        self.label_4.setText(QCoreApplication.translate("main", u"nama_nahkoda", None))
        ___qtablewidgetitem2 = self.tableWidget_2.horizontalHeaderItem(0)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("main", u"id_nahkoda", None));
        ___qtablewidgetitem3 = self.tableWidget_2.horizontalHeaderItem(1)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("main", u"nama_nahkoda", None));
        self.simpan_nahkoda.setText(QCoreApplication.translate("main", u"Simpan", None))
        self.ubah_nahkoda.setText(QCoreApplication.translate("main", u"Ubah", None))
        self.hapus_nahkoda.setText(QCoreApplication.translate("main", u"Hapus", None))
        self.groupBox_4.setTitle(QCoreApplication.translate("main", u"Kapal", None))
        self.label_7.setText(QCoreApplication.translate("main", u"id_kapal", None))
        self.label_8.setText(QCoreApplication.translate("main", u"nama_kapal", None))
        self.label_9.setText(QCoreApplication.translate("main", u"nahkoda", None))
        self.comboBox.setItemText(0, QCoreApplication.translate("main", u"Hendra", None))
        self.comboBox.setItemText(1, QCoreApplication.translate("main", u"Rahmat", None))
        self.comboBox.setItemText(2, QCoreApplication.translate("main", u"Jamal", None))

        self.label_10.setText(QCoreApplication.translate("main", u"alat_tangkap", None))
        self.comboBox_2.setItemText(0, QCoreApplication.translate("main", u"jaring", None))
        self.comboBox_2.setItemText(1, QCoreApplication.translate("main", u"pancing", None))
        self.comboBox_2.setItemText(2, QCoreApplication.translate("main", u"bubu", None))
        self.comboBox_2.setItemText(3, QCoreApplication.translate("main", u"rawai", None))
        self.comboBox_2.setItemText(4, QCoreApplication.translate("main", u"purse seine", None))

        self.label_11.setText(QCoreApplication.translate("main", u"admin_input", None))
        ___qtablewidgetitem4 = self.tableWidget_4.horizontalHeaderItem(0)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("main", u"id_kapal", None));
        ___qtablewidgetitem5 = self.tableWidget_4.horizontalHeaderItem(1)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("main", u"nama_kapal", None));
        ___qtablewidgetitem6 = self.tableWidget_4.horizontalHeaderItem(2)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("main", u"nahkoda", None));
        ___qtablewidgetitem7 = self.tableWidget_4.horizontalHeaderItem(3)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("main", u"alat_tangkap", None));
        ___qtablewidgetitem8 = self.tableWidget_4.horizontalHeaderItem(4)
        ___qtablewidgetitem8.setText(QCoreApplication.translate("main", u"admin_input", None));
        self.simpan_kapal.setText(QCoreApplication.translate("main", u"Simpan", None))
        self.ubah_kapal.setText(QCoreApplication.translate("main", u"Ubah", None))
        self.hapus_kapal.setText(QCoreApplication.translate("main", u"Hapus", None))
        self.groupBox_2.setTitle(QCoreApplication.translate("main", u"Alat Tangkap", None))
        self.label_5.setText(QCoreApplication.translate("main", u"id_alat", None))
        self.label_6.setText(QCoreApplication.translate("main", u"nama_alat", None))
        self.simpan_alat.setText(QCoreApplication.translate("main", u"Simpan", None))
        self.ubah_alat.setText(QCoreApplication.translate("main", u"Ubah", None))
        self.hapus_alat.setText(QCoreApplication.translate("main", u"Hapus", None))
        ___qtablewidgetitem9 = self.tableWidget_3.horizontalHeaderItem(0)
        ___qtablewidgetitem9.setText(QCoreApplication.translate("main", u"id_alat", None));
        ___qtablewidgetitem10 = self.tableWidget_3.horizontalHeaderItem(1)
        ___qtablewidgetitem10.setText(QCoreApplication.translate("main", u"nama_alat", None));
        self.groupBox_5.setTitle(QCoreApplication.translate("main", u"Keberangkatan", None))
        self.label_12.setText(QCoreApplication.translate("main", u"id_berangkat", None))
        self.ubah_berangkat.setText(QCoreApplication.translate("main", u"Ubah", None))
        self.label_15.setText(QCoreApplication.translate("main", u"kapal", None))
        self.label_14.setText(QCoreApplication.translate("main", u"admin_input", None))
        self.simpan_berangkat.setText(QCoreApplication.translate("main", u"Simpan", None))
        self.hapus_berangkat.setText(QCoreApplication.translate("main", u"Hapus", None))
        self.label_16.setText(QCoreApplication.translate("main", u"tanggal", None))
        self.label_13.setText(QCoreApplication.translate("main", u"tujuan", None))
        self.menuFish_it.setTitle(QCoreApplication.translate("main", u"Fish it", None))
    # retranslateUi

