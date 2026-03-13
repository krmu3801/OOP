class Araba: #class

    def __init__(self,marka,model,renk,hiz): #attributes-features

        self.marka=marka
        self.model=model
        self.renk=renk
        self.hiz=hiz
        self.calisiyormu=False #True yapınca da değişiyor.

    def hareket(self):  #behaviours-method

        if not self.calisiyormu: #not False oldu yani True.
            print(f" {self.marka} {self.model} {self.renk} renkli araç çalıştırıldı.") #formatlı yazdırma kullanarak printin içine değişken mi ne yazabiliyormuş.
        else:
            print(f" {self.marka} araç zaten çalışıyor.")

    def bilgiver(self):
        durum="Çalışıyor" if not self.calisiyormu else "Duruyor"
        print(f" {self.marka} {self.model} {self.renk} {self.hiz} Durum: {durum}")
