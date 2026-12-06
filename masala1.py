class Foydalanuvchi:
    def __init__(self, ism, username, parol):
        self.ism = ism
        self.username = username
        self.__parol = parol

    def tekshir(self, parol):
        return self.__parol == parol

    def parolni_ozgartir(self, eski_parol, yangi_parol):
        if not self.tekshir(eski_parol):
            print("Xato: eski parol noto'g'ri!")
            return False
        if eski_parol == yangi_parol:
            print("Xato: yangi parol eskisi bilan bir xil bo'lmasin!")
            return False
        self.__parol = yangi_parol
        print("Parol muvaffaqiyatli o'zgartirildi.")
        return True


user = Foydalanuvchi("Ali", "ali_01", "abc123")
print(user.tekshir("abc123"))
print(user.parolni_ozgartir("abc123", "new456"))
print(user.tekshir("abc123"))
print(user.tekshir("new456"))

user2 = Foydalanuvchi("Vali", "vali_02", "qwerty")
print(user2.tekshir("qwerty"))
user2.parolni_ozgartir("noto'g'ri", "yangi789")
print(user2.tekshir("qwerty"))