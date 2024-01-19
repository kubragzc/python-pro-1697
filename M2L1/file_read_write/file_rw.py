# # Bu kod parçacığı bir metin dosyasının tamamını okumamızı sağlar
# f = open(r'M2L1\file_read_write\metin_belgesi.txt', 'r', encoding='utf-8')
# text = f.read()
# print(text)
# f.close()

# Daha kısa bir versiyonu:
# with open('M2L1\file_read_write\metin_belgesi.txt', 'r', encoding='utf-8') as f:
#    print(f.read())


# Ve işte bir metin dosyasının tamamını nasıl yeniden yazabileceğimiz:
# f = open(r'M2L1\file_read_write\yeni_metin_belgesi.txt', 'w', encoding='utf-8')
# text = 'Yeni Yazı'
# f.write(text)
# f.close()

#Bir metin dosyasına yazı ekleme
# f = open(r'M2L1\file_read_write\metin_belgesi.txt', 'a', encoding='utf-8')
# text = 'Yine'
# f.write(text)
# f.close()


#Bir dosya konumundaki bütün belge isimlerini listeleme
import os
print(os.listdir('M2L1\images'))
