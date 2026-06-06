import random
liste=['mengene','karyola','kütüphane','vişne','konaklama','eğitmen','serüvenci']

def get_word():
    word=random.choice(liste)
    return word.upper()
def play(word):
    word_display="_"*len(word)
    guessed=False
    guessed_letters=[]
    guessed_words=[]
    tries=4
    print('hadi başlayalım.'%d hakkın var.%(tries))
    print(world_display)
    print(\n)

    while not guessed and tries>0:
        guess=input('Tahminde bulunun:' ).upper()
        if len(guess)==1 and guess.isalpha():
            if guess in guessed_letters:
                print(''%s harfini daha önce denediniz!!!' %(guess))

            #burada eksık var sanırım
        if guessed:
            print('Tebrikler'.)
        else:
            print('Kendini geliştirmelisin' . Doğru cevap:%s'%(word))




