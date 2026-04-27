#4-m
class Kitob:
    def __init__(self, nomi, muallif):
        self.nomi = nomi
        self.muallif = muallif
        
    def info(self):
        print(f"{self.muallif}: kitob {self.nomi} chiqaradi")
        

class Darslik(Kitob):
    def info(self):
        super().info()
        print("Bu darslik")
