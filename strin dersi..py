#isim='Muhammet'   #tek tırnak kullanarakta yazılabılır.
    #01234567 numralandırma ılk harf ıcın 0 ıle baslar.
    #print(isim[2]) #2 nuaraya denk gelen harfi ekrana yazdırır.

   # print(isim[2])

#ilk 3 harf almak ısterse kacıncıdan baslayıp kacıncıda bıtecegı ıkı rakam gırılir
#araya : koyulur.

#isim="Zeynep"
#print(isim[3])
#print(isim[0:3]) # 0 dan baslar 3 e denk gelen harfe kadar alır ama 3 dahıl olmaz
#cok uzun bır metınde sondan harf almak için en son -1 ile sayılarak baslar.

#isim="zeynep"
#print(isim[-1])  son harfi yazar.
#print(isim[-4:-1])  #-4 dahil olmaz. sondan baslar denk gelenelerı yazar.

 #print(len(isim)) ismin harf sayısını verır
 #print(isim.title()) ismin bas harfını buyuk yapar
 #print(isim.upper()) hepsini buyuk harf yapar.
 #print(isim.lower()) butun harfleri kucultur
 #print(isim.find("e")) e harfının kacıncı sırada oldugunu gsterır.
 #print(isim.replace("gidiyor","gitmiyor")) gidiyor kelımesını gitmıyor olarak degıstırır.

isim=input("isminizi girirniz: ")
print(isim.title())


