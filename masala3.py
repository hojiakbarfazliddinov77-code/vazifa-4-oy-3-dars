class Avtomobil:
    def __init__(self, model):
        self.model = model
        self.__eshik_ochiq = False

    def eshikni_och(self):
        if self.__eshik_ochiq:
            print(f"{self.model} eshigi allaqachon ochiq.")
            return False
        self.__eshik_ochiq = True
        print(f"{self.model} eshigi ochildi.")
        return True

    def eshikni_yop(self):
        if not self.__eshik_ochiq:
            print(f"{self.model} eshigi allaqachon yopiq.")
            return False
        self.__eshik_ochiq = False
        print(f"{self.model} eshigi yopildi.")
        return True

    def holat(self):
        if self.__eshik_ochiq:
            print(f"{self.model} eshigi hozir ochiq.")
        else:
            print(f"{self.model} eshigi hozir yopiq.")


mashina = Avtomobil("Chevrolet Cobalt")
mashina.holat()
mashina.eshikni_och()
mashina.holat()
mashina.eshikni_och()
mashina.eshikni_yop()
mashina.holat()
mashina.eshikni_yop()