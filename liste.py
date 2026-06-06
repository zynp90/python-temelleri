#liste=['a','b','c','d','z','k']
#print(liste[0])#saymaya sıfırdan baslar a yı yazdırır.

#print(liste[2:5])#2 den baslar 5 dahıl olmaz. (c,d,z) yazdırır
#nested iç içe liste
#n_list=['merhaba',[2,3,4,5,6,7]]

#print(n_list[0][1]) #e harfını yadırdı.
#print(n_list[1][3])#5 yazdrdı

#print(liste[:])#listedekının basından sonuna kadar yazdr
#print(liste[5:])#5ten sonuna kadar yazdr

#tek=[1,3,5]
#tek.append(7)# eleman eklemek ıcın append kullandık sıra bıldırmedık oyuzden sona ekledı
#print(tek) #cıktı [1,3,5,7] olur
#tek.extend([9,11,13])#bırden fazla eklerken

#print(tek)#[1,3,5,7,9,11,13] olr
# listeye eleman eklemede kaldık:)
#liste=[2,4,6]
#print(liste + [5,3,1])   #2,4,6,5,3,1 olur
#print(["müdür"] * 3)   #[müdür ,müdür ,müdür] olr

# tek=[5,11]
tek.insert(0,3)
print(tek)# 3,5,11 olur. 0 nomara önüne 3 ü ekle demıs olduk ınsert ıle
tek[2:2]=[7,9]
print(tek)
[3,5,7,9,11] kod cıktısı devamında oldugu ıcın ılk lısteden devam edıyor
append() lıstenın sonuna elemamn ekler
extencion()bır lıstenın tum ogelerını baska br lısteye ekler
insert()tanımlanan indekse bir öğe ekler
remove(verılen bır elemanı lısteden kaldırır
pop()verilen dizindeki/indeksteki bir öğeyi döndürür ve kaldırır
clear()tum elemanları listeden kaldırır
index()eşleşen bir elemanın dizinini döndürür
count()bağımsız değişken olarak iletilen öğelerin sayısını döndürür
sort()listedeki öğeleri artan düzende sıralar
reverse()listedeki öğelerin sırasını tersine çevirir
copy()listenin bir kopyasını döndürür
