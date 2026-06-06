#class selamlama:
   # def selam(self,isim):
      #  print("merhaba",isim)
#merhaba=selamlama()
#merhaba.selam("sevgili ailem")
from typing import override


#KALITIM MİRAS
#ana sınıf
#class hayvan:
 #   def yemekye(self):
       #print("şu an yemek yiyorum")
  #  def uyu(selfself):
       # print("şu an uyuyotum")
##türetilen sınıf
#class köpek(hayvan):
    #def havla(self):
        #print("şu an havlıyorum")
#create object of the dog class
#k1=köpek()
#ana sınıfın meteotlerını çagırıyoruz
#k1.yemekye()
#k1.uyu()
#türetilmiş sınıfın metotları
#k1.havla()


#OOP(KAPSÜLLEME)
#ÇOK BİÇİMLİLİK
#SINIF TANIMLAMA:
class personel:

    def __init__(self,isim,birim,yaş):

        self.isim=isim
        self.birim=birim
        self.yaş=yaş

memur=personel("ali","muhasebe",35)
müdür=personel("zeynep","personel",30)
print("memur ismi:{0}".format(memur.isim))
print("{0} müdür,{1} biriminde çalışmakta ve {2} yaşında.".format(müdür.isim,müdür.birim,müdür.yaş))
#NOT:
#override(gecersiz kılma)
#overloading(operatör aşırı yüklemesi)
#oop veri gizleme(data encapsulation)