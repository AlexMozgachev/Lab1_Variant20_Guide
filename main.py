import sys
from math import sin, cos
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QFormLayout,
    QTabWidget, QLabel, QLineEdit, QPushButton, QMessageBox
)
from PyQt6.QtGui import QDoubleValidator, QIntValidator


class Lab1Var20App(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Лабораторная работа №1 — Вариант 20")
        self.resize(500, 440)

        main_layout = QVBoxLayout()

        # Создаем виджет с вкладками для переключения между заданиями
        self.tabs = QTabWidget()
        self.tab1 = QWidget()
        self.tab2 = QWidget()

        self.setup_tab1()
        self.setup_tab2()

        self.tabs.addTab(self.tab1, "Задание №1 (Формулы)")
        self.tabs.addTab(self.tab2, "Задание №2 (Форвардный контракт)")

        main_layout.addWidget(self.tabs)
        self.setLayout(main_layout)

    # ================= ИНТЕРФЕЙС ЗАДАНИЯ №1 =================
    def setup_tab1(self):
        layout = QVBoxLayout()

        row_alpha = QHBoxLayout()
        row_alpha.addWidget(QLabel("Введите угол α (рад):"))
        self.input_alpha = QLineEdit()
        self.input_alpha.setPlaceholderText("Тест: 0.5")
        self.input_alpha.setValidator(QDoubleValidator())
        row_alpha.addWidget(self.input_alpha)
        layout.addLayout(row_alpha)

        row_z1 = QHBoxLayout()
        row_z1.addWidget(QLabel("Результат z1:"))
        self.output_z1 = QLineEdit()
        self.output_z1.setReadOnly(True)
        row_z1.addWidget(self.output_z1)
        layout.addLayout(row_z1)

        row_z2 = QHBoxLayout()
        row_z2.addWidget(QLabel("Результат z2:"))
        self.output_z2 = QLineEdit()
        self.output_z2.setReadOnly(True)
        row_z2.addWidget(self.output_z2)
        layout.addLayout(row_z2)

        row_btns = QHBoxLayout()
        btn_calc1 = QPushButton("Вычислить")
        btn_clear1 = QPushButton("Очистить")
        btn_close1 = QPushButton("Закрыть")
        row_btns.addWidget(btn_calc1)
        row_btns.addWidget(btn_clear1)
        row_btns.addWidget(btn_close1)
        layout.addLayout(row_btns)

        layout.addStretch()  # Прижимает элементы к верху окна
        self.tab1.setLayout(layout)

        btn_calc1.clicked.connect(self.calculate_task1)
        btn_clear1.clicked.connect(self.clear_task1)
        btn_close1.clicked.connect(self.close)

    # ================= ИНТЕРФЕЙС ЗАДАНИЯ №2 =================
    def setup_tab2(self):
        layout = QFormLayout()

        self.in_v_val = QLineEdit()
        self.in_v_val.setPlaceholderText("Тест 1: 200000 | Тест 2: 50000")
        self.in_v_val.setValidator(QDoubleValidator(0.0, 1e12, 4))
        layout.addRow("Валютная выручка V_вал (у.е.):", self.in_v_val)

        self.in_t_dn = QLineEdit()
        self.in_t_dn.setPlaceholderText("Тест 1: 73 | Тест 2: 146")
        self.in_t_dn.setValidator(QIntValidator(1, 36500))
        layout.addRow("Срок контракта T_дн (дней):", self.in_t_dn)

        self.in_k_spot = QLineEdit()
        self.in_k_spot.setPlaceholderText("Тест: 90")
        self.in_k_spot.setValidator(QDoubleValidator(0.0, 1e6, 4))
        layout.addRow("Текущий спот-курс K_спот (руб./у.е.):", self.in_k_spot)

        self.in_r_rub = QLineEdit()
        self.in_r_rub.setPlaceholderText("Тест: 0.15")
        self.in_r_rub.setValidator(QDoubleValidator(-1.0, 10.0, 6))
        layout.addRow("Рублевая ставка r_руб (в долях ед.):", self.in_r_rub)

        self.in_r_val = QLineEdit()
        self.in_r_val.setPlaceholderText("Тест: 0.05")
        self.in_r_val.setValidator(QDoubleValidator(-1.0, 10.0, 6))
        layout.addRow("Валютная ставка r_вал (в долях ед.):", self.in_r_val)

        self.in_precision = QLineEdit("2")
        self.in_precision.setValidator(QIntValidator(0, 10))
        layout.addRow("Точность округления T (знаков):", self.in_precision)

        self.out_k_forv = QLineEdit()
        self.out_k_forv.setReadOnly(True)
        layout.addRow("Форвардный курс K_форв (руб./у.е.):", self.out_k_forv)

        self.out_c_bank = QLineEdit()
        self.out_c_bank.setReadOnly(True)
        layout.addRow("Комиссия банка C_банк (руб.):", self.out_c_bank)

        self.out_y = QLineEdit()
        self.out_y.setReadOnly(True)
        layout.addRow("Чистая рублевая выручка Y (руб.):", self.out_y)

        btn_layout = QHBoxLayout()
        btn_calc2 = QPushButton("Рассчитать")
        btn_clear2 = QPushButton("Очистить")
        btn_close2 = QPushButton("Закрыть")
        btn_layout.addWidget(btn_calc2)
        btn_layout.addWidget(btn_clear2)
        btn_layout.addWidget(btn_close2)
        layout.addRow(btn_layout)

        self.tab2.setLayout(layout)

        btn_calc2.clicked.connect(self.calculate_task2)
        btn_clear2.clicked.connect(self.clear_task2)
        btn_close2.clicked.connect(self.close)

    # ================= ЛОГИКА ЗАДАНИЯ №1 =================
    def clear_task1(self):
        self.input_alpha.clear()
        self.output_z1.clear()
        self.output_z2.clear()

    def calculate_task1(self):
        try:
            text_alpha = self.input_alpha.text().replace(",", ".")
            if not text_alpha:
                raise ValueError("Поле угла α не должно быть пустым!")
            alpha = float(text_alpha)

            z1 = 1 / (1 + sin(alpha) ** 2) + 1 / (1 + cos(alpha) ** 2)
            sin_cos_sq = (sin(alpha) ** 2) * (cos(alpha) ** 2)
            z2 = (3 + sin_cos_sq) / (2 + sin_cos_sq)

            self.output_z1.setText(f"{z1:.6f}")
            self.output_z2.setText(f"{z2:.6f}")
        except ValueError:
            QMessageBox.warning(self, "Ошибка ввода", "Введите корректное число для угла α!")
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Сбой расчета: {e}")

    # ================= ЛОГИКА ЗАДАНИЯ №2 =================
    def clear_task2(self):
        for field in [
            self.in_v_val, self.in_t_dn, self.in_k_spot, self.in_r_rub, self.in_r_val,
            self.out_k_forv, self.out_c_bank, self.out_y
        ]:
            field.clear()
        self.in_precision.setText("2")

    def calculate_task2(self):
        try:
            v_val = float(self.in_v_val.text().replace(",", "."))
            t_dn = int(self.in_t_dn.text())
            k_spot = float(self.in_k_spot.text().replace(",", "."))
            r_rub = float(self.in_r_rub.text().replace(",", "."))
            r_val = float(self.in_r_val.text().replace(",", "."))
            digits = int(self.in_precision.text())

            if v_val <= 0 or t_dn <= 0 or k_spot <= 0:
                raise ValueError("Выручка, срок и курс должны быть строго больше нуля!")
            if r_rub < 0 or r_val < 0:
                raise ValueError("Процентные ставки не могут быть отрицательными!")
            if 1 + r_val * (t_dn / 365) == 0:
                raise ZeroDivisionError("Знаменатель в формуле форвардного курса равен нулю!")
            if digits < 0:
                raise ValueError("Количество знаков округления не может быть отрицательным!")

            k_forv = k_spot * (1 + r_rub * (t_dn / 365)) / (1 + r_val * (t_dn / 365))

            if v_val >= 100000:
                c_bank = v_val * k_forv * 0.005
            else:
                c_bank = v_val * k_forv * 0.012

            y = v_val * k_forv - c_bank

            self.out_k_forv.setText(f"{k_forv:.{digits}f}")
            self.out_c_bank.setText(f"{c_bank:.{digits}f}")
            self.out_y.setText(f"{y:.{digits}f}")

        except ValueError as ve:
            msg = str(ve) if any(w in str(ve) for w in ["должны", "не могут", "округления"]) else "Заполните все поля корректными числами!"
            QMessageBox.warning(self, "Ошибка входных данных", msg)
        except ZeroDivisionError as zde:
            QMessageBox.warning(self, "Математическая ошибка", str(zde))
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Сбой расчета: {e}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Lab1Var20App()
    window.show()
    sys.exit(app.exec())
