

#DOSYALARI ÇALIŞMA:
#r modu: okuma modu 8dosya yoksa hata veriri)
#w :yazma :(dosya yoksa oluşturur9
#r+: hem okuma hem yazma
#a :dosyanın sonuna ekleme modu
#b modu :binary mod
#dosyaları kapatma
#with open yapısı
#ikinci kısım: DOSYALARI OKUMA
#read()
#readline()  #tek satır okur
#readlines()   satır satır okuyor

#f=open("deneme.txt","r")
#icerik=f.read()
#print(icerik)
#f.close()


#with open("denme.txt","r") as f: ===with kullanınca close emrine gerek yok bundan snra girinti verıp ıslem yazılır ve gırıntıden cıkınca dosya otomatık kapanır.
     #icerik=f.read()  dosyayı okuttuk
     #print(icerek)    dosyayyı yazdırdık
    #"r" modu varsayılandır bu komut verılmedıgınde r varsayılan modu ıle calısır dosya.

 #for i in range(10):
      #print(i)   0 dan 9 a kadar sıralı yazdırır
      #print(i,end="-") yazdırırken arada tire koyar
      #print(i,end="") bitişik olarak yanyana yazdırır
 #örn: with open("deneme txt") as f:
            #içerik=f.readlines()
            #print(icerik)
            #for satır in icerik:
               #print(satır,end="")
#satır satır okuyarak arada bosluk olmadan yazdırır

#f.seek(0) komutu  gorunce başa doner

#with open("deneme.txt") as f:
  # okunacak_miktar = 10
   #icerik=f.read(okunacak_miktar)
  # print(icerik) #bu kod icerıgı hepsını yazdırır. read(10) yazarsan 10 karakerlık yazdırır. karakter sayısını belırleyebılırsın
  # while len(icerik)>0:
    #  print(icerik,end="")
    #  icerik=f.read(okunacak_miktar)

#read() fonksiyonunu çok uzun dosyalarda parça parça yukleme yaparak okuyabılmek ıcın kullanabılırsn.
#mesela: yukarıdakı koda while döngüsü ekleyerek 10 karakter 10 karekter okunma saglar.


#DOSYA ya YAZMA
#with open("deneme2.txt","w") as f: # w yazma modunda dosyaya yazdırılır dosya yoksa olusturur oyle yazdırır.
     # EGER r yanı okuma modu olsaydı dosya yoksa hata mesajı verır
    #f.write("Merhaba") #bu kod çalıstıgında deneme2 adında dosya olustu ve ıcınde merhaba yazıyor.


#with open("deneme.txt") as okunacak: #yazılmazsa r varsayılanı alır okuma yapar.
   # with open("deneme2.txt","w") as yazılacak:
     #   for satir in okunacak:
        #    yazılacak.write(satir) #bu işlemde deneme dosyasındakıler aynen deneme2 dosyasınada yazdırıldı
 #EĞER okuyup yazdırmak ıstedıgın dosya resım formatında ıse yanı foto yu aynen dıger dosyaya kopyalamak ıcın
 #"rb"  yazdırmak ıcınde "wb" kullan.



   #import os
      #print(os.getcwd()) dosya yolunu gosterır.
      #dosya yolunu degıdtrmk ıcın
      #os.chdir("yenı dosya yolunu yaz") dosya yolunu degstrdı
      #print(os.getcwd()) yenı dosya yolunu yazdrdı.
      #os.chdir("dosya adı")
      #print(os.listdir()) bana klasor ıcındekı doyarın adını yazdırdı.
      #os.mkdir("yeni klasor adı") yenı klasor olusturdu
      #os.rmdir("silmek ıstedıgın klasr adı") eger bu ısım de dsya yoksa hata verır.
      #os.makedirs("1. klasör/2. klasör") iç içe klasor olustrdu. iç içe klasoru slmek ıcnde:
      #os.removedirs(usttekı parantezdekılerı yaz) sılındı.
      #os.rename("eskı dosya adı.txt","yenı adı.txt") dosya adı degstı.