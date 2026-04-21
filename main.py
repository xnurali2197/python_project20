class Kompyuter:
    def __init__(self, marka, model, yil):
        self.marka = marka
        self.model = model
        self.yil = yil
        self.protsessor = Protsessor()
        self.ram = Ram()
        self.hdd = Hdd()

    def malumot(self):
        print(f"Marka: {self.marka}")
        print(f"Model: {self.model}")
        print(f"Yil: {self.yil}")
        self.protsessor.malumot()
        self.ram.malumot()
        self.hdd.malumot()

class Protsessor:
    def __init__(self):
        self.nomi = "Intel Core i7"
        self.tezligi = "3.2 Ghz"

    def malumot(self):
        print(f"Protsessor nomi: {self.nomi}")
        print(f"Protsessor tezligi: {self.tezligi}")

class Ram:
    def __init__(self):
        self.hajmi = "16 Gb"
        self.turi = "DDR4"

    def malumot(self):
        print(f"Ram hajmi: {self.hajmi}")
        print(f"Ram turi: {self.turi}")

class Hdd:
    def __init__(self):
        self.hajmi = "1 Tb"
        self.turi = "Ssd"

    def malumot(self):
        print(f"Hdd hajmi: {self.hajmi}")
        print(f"Hdd turi: {self.turi}")

class Foydalanuvchi:
    def __init__(self, ismi, familiyasi, kompyuter):
        self.ismi = ismi
        self.familiyasi = familiyasi
        self.kompyuter = kompyuter

    def malumot(self):
        print(f"Ismi: {self.ismi}")
        print(f"Familiyasi: {self.familiyasi}")
        self.kompyuter.malumot()

kompyuter = Kompyuter("Asus", "Vivobook", 2020)
foydalanuvchi = Foydalanuvchi("Ali", "Aliyev", kompyuter)
foydalanuvchi.malumot()

class Universitet:
    def __init__(self, nomi):
        self.nomi = nomi
        self.fakultetlar = []

    def fakultet_qoshish(self, fakultet):
        self.fakultetlar.append(fakultet)

    def malumot(self):
        print(f"Universitet nomi: {self.nomi}")
        for fakultet in self.fakultetlar:
            fakultet.malumot()

class Fakultet:
    def __init__(self, nomi):
        self.nomi = nomi
        self.kafedralar = []

    def kafedra_qoshish(self, kafedra):
        self.kafedralar.append(kafedra)

    def malumot(self):
        print(f"Fakultet nomi: {self.nomi}")
        for kafedra in self.kafedralar:
            kafedra.malumot()

class Kafedra:
    def __init__(self, nomi):
        self.nomi = nomi
        self.oqituvchilar = []

    def oqituvchi_qoshish(self, oqituvchi):
        self.oqituvchilar.append(oqituvchi)

    def malumot(self):
        print(f"Kafedra nomi: {self.nomi}")
        for oqituvchi in self.oqituvchilar:
            oqituvchi.malumot()

class Oqituvchi:
    def __init__(self, ismi, familiyasi):
        self.ismi = ismi
        self.familiyasi = familiyasi

    def malumot(self):
        print(f"Ismi: {self.ismi}")
        print(f"Familiyasi: {self.familiyasi}")

universitet = Universitet("Tashkent Davlat Universiteti")
fakultet1 = Fakultet("Informatika")
fakultet2 = Fakultet("Matematika")
universitet.fakultet_qoshish(fakultet1)
universitet.fakultet_qoshish(fakultet2)

kafedra1 = Kafedra("Dasturiy injiniring")
kafedra2 = Kafedra("Algoritmika")
fakultet1.kafedra_qoshish(kafedra1)
fakultet1.kafedra_qoshish(kafedra2)

oqituvchi1 = Oqituvchi("John", "Doe")
oqituvchi2 = Oqituvchi("Jane", "Doe")
kafedra1.oqituvchi_qoshish(oqituvchi1)
kafedra1.oqituvchi_qoshish(oqituvchi2)

universitet.malumot()