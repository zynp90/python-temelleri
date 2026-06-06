#def selamlama( isim ):

    #print('Merhaba' + ' ' + isim  +' ' + 'Günaydın')


#isim=input("Lütfen isminizi girin: ")
#selamlama(isim)

#def mutlak_deger(sayı):
    # bu sayı girilen sayının mutlak degerını dondurur
   # if sayı >= 0:
     #   return sayı
   # else:
     #   return -sayı
#print(mutlak_deger(11))
#print(mutlak_deger(-26))
#print(mutlak_deger(7))

def deneme_fonk():
    x=26  #yerel fonk. iç kısımda önce bu çalışır
    print('fonksiyon içindeki x değeri : ' , x)
x=34 # global fonksiyon dış kısımda girintilere dikkat et.

deneme_fonk()
print('fonksiyon dışındaki x değeri :' , x)











