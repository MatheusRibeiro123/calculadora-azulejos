from area import Retangulo
import math

while True:

    piso_a= float(input("Digite a medida de um lado do piso: "))
    piso_b= float(input("Digite a medida do outro lado do piso: "))

    piso1 = Retangulo(piso_a , piso_b)

    az_1= float(input("Digite a medida de um lado do azulejo:"))
    az_2= float(input("Digite a medida do outro lado do azulejo: "))

    azulejo1 = Retangulo(az_1,az_2)

    area_piso= piso1.area()
    area_azulejo= azulejo1.area()

    quatidade_azulejo = area_piso / area_azulejo

    if area_piso% area_azulejo == 0:
     print(f"A quantidade exata de azulejos para preencher o piso é de{quatidade_azulejo}")

    else:
       print(f"A quantidade mínima de azulejos para preencher o piso é de{math.ceil(quatidade_azulejo)}")