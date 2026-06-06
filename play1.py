#import random
#sayı=random.randint(1,100)  #sayı tahmin oyunu
#deneme=0

#while True:
    #guess=input('1 ile 100 arasında bir sayı giriniz: ')
    #if not guess.isdigit():   #(eğer rakam değilse diyor)#girdinin sayı olup olmadığını kontrol et
    #  print('Lütfen geçerli bir sayı girin:')
     # continue
    #guess=int(guess)
    #deneme +=1 #girişime 1 ekle
    #if guess<sayı:
        #print('Çok düşük! Tekrar denemelisin.')
    #elif guess>sayı:
       # print('Çok yüksek! Tekrar denemelisin.')
    #else:
       # print(f'Tebrikler! {deneme} denemede bildin.')

        #break





import random
sayı=random.randint(7,100)
deneme=0
while True:
     tahmin=input('Lütfen  7 ile 100 arası sayı girirniz: ')
     if not tahmin.isdigit():
         print('Lütfen geçerli bir sayı giriniz: ')
         continue
     tahmin=int(tahmin)
     deneme +=1
     if tahmin>100:
         print('Geçersiz sayı lütfen 7 ile 100 arası sayı giriniz:')
     elif tahmin<7:
         print('Geçersiz sayı lütfen 7 ile 100 arası sayı giriniz:')

     elif tahmin<sayı:
         print('Lütfen daha büyük bir sayı giriniz:')
     elif tahmin>sayı:
          print('Lütfen daha küçük bir sayı giriniz: ')
     else:
          print(f'Tebrikler {deneme} denemede bildiniz.  ')
          break








