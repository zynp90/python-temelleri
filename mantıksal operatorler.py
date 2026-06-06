#eger ehlıyetın varsa ve araban varsa araba kullanabilirsin
#eger ehliyetin veya araban varsa: araba kullanmana çok az kaldı
#eger hiçbiri yoksa: araba kullanmana çok zaman var
#from operator import truediv
#and or not ögrendık.
ehliyet=False
araba=True


if ehliyet and araba:
     print("araba kullanabilirsin")

elif araba and not ehliyet:
    print("Sürücü kursumuza kayıt olarak araba kullanmaya başlayabilirsin")

elif araba or ehliyet:
    print("araba kullanmana az kaldı")

else:
    print("araba kullanmana çok zaman var")

