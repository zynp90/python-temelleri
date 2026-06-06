x=9
y=5
print(x+y)
print(x-y)
print(x*y)
print(x/y)

print(x//y) # sayıları tam olarak boler virgul bırakmaz

print(x%y) # bolenden kalan sayıyı gosterır
print(x**y) #üslü ifade olarak cevap verır

print(int(x)+int(y))

print(round(9.8)) #round sayıyı yuvarlar
print(abs(-9)) #abs mutlak deger alır
import math #math kütüphanesını ekledı
print(math.sqrt(9))
print(min(8,9,6))
print(max(8,9,6))

#örnek:kullanıcıdan 2 tane sayı gırmesını ıste ve toplamını yazdır.

x=input("ilk sayıyı giriniz: ")
y=input("ikinci sayıyı giriniz: ")

print(int(x)+int(y))
