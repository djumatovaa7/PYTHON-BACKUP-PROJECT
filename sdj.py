import shutil
import os

class Backup():
    def __init__(self):
        self.papka = 'backup'
    def zaxiralash(self,fayl):
     if not os.path.exists(fayl):
        print('Fayl topilmadi!')
        return

     os.makedirs(self.papka,exist_ok=True)
     shutil.copy(fayl,self.papka)
     print('Fayl muvaffaqiyatli zaxiralandi!')
    def royxat(self):
        if os.path.exists(self.papka):
            print(os.listdir(self.papka))
        else:
            print('Zaxira papkasi mavjud emas!')
dastur=Backup()
dastur.zaxiralash('dasturlar.txt')
dastur.royxat()