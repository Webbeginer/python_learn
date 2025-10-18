#belajar menggunakan numpy
import numpy as np

matrik_a= np.array([(6,4), (3,4)])
print(f"ini adalah isi dari matrik a: \n{matrik_a}")
matrik_b= np.array([(8,5), (6,7)])
print(f"ini adalah isi dari matrik a: \n{matrik_b}")
jumlah_matrik= matrik_a + matrik_b
print(f"inilah hasil dari penjumalhan matrik: \n{jumlah_matrik}")
def menghitung_determinan(matrik):
    elemen_matrik= matrik.copy()
    elemen_a= elemen_matrik[0,0]
    elemen_b= elemen_matrik[0,1]
    elemen_c= elemen_matrik[1,0]
    elemen_d= elemen_matrik[1,1]
    determinan_matrik= (elemen_a*elemen_d)-(elemen_b*elemen_c)
    return determinan_matrik
det_matrik_a= menghitung_determinan(matrik_a)
print(f"hasil menghitung determinan matrik: {det_matrik_a}")
det_matrik_b= menghitung_determinan(matrik_b)
print(f"hasil menghitung determinan matrik: {det_matrik_b}")