class Kitob:
    def __init__(self, nomi, muallif):
        self.nomi = nomi
        self.muallif = muallif
        self.__ijarada = False

    def ijaraga_ber(self):
        if self.__ijarada:
            print(f"'{self.nomi}' kitobi allaqachon ijarada.")
            return False
        self.__ijarada = True
        print(f"'{self.nomi}' kitobi ijaraga berildi.")
        return True

    def qaytarish(self):
        if not self.__ijarada:
            print(f"'{self.nomi}' kitobi allaqachon kutubxonada.")
            return False
        self.__ijarada = False
        print(f"'{self.nomi}' kitobi kutubxonaga qaytarildi.")
        return True

    def holat(self):
        if self.__ijarada:
            print(f"'{self.nomi}' ({self.muallif}) — ijarada")
        else:
            print(f"'{self.nomi}' ({self.muallif}) — kutubxonada mavjud")


kitob = Kitob("O'tkan kunlar", "Abdulla Qodiriy")
kitob.holat()
kitob.ijaraga_ber()
kitob.holat()
kitob.ijaraga_ber()
kitob.qaytarish()
kitob.holat()
kitob.qaytarish()