import os
os.system("cls")

from random import choice

def bosh_doska_hosil_qil():
    return [[1,2,3],[4,'x',6],[7,8,9]]

def doskani_korsat(doska):
    print("-------------")
    for row in doska:
        print("|", row[0], "|", row[1], "|", row[2], "|")
        print("-------------")
          
def bosh_maydonlar(doska):
    bosh_raqamlar = []
    for row in range(3):
        for col in range(3):
            if doska[row][col] not in ['0', 'x'] :  
                bosh_raqamlar.append(doska[row][col])
    return bosh_raqamlar
 

def foydalanuvchi_tanlasin(doska):
    son = int(input("Sizni navbatingiz: "))
    while(son not in bosh_maydonlar(doska)):
        son = int(input("Bosh maydonlarni tanlang, iltimos: "))
    for row in range(3):
        for col in range(3):
            if doska[row][col] == son:
                doska[row][col] = '0'
    

def golib_bormi(doska, belgi):
    for row in doska:
        if row[0] == row[1] == row[2] == belgi:
            return True

    for col in range(3):
        if doska[0][col] == doska[1][col] == doska[2][col] == belgi:
            return True

    if doska[0][0] == doska[1][1] == doska[2][2] == belgi:
        return True

    if doska[0][2] == doska[1][1] == doska[2][0] == belgi:
        return True

    return False




def kompyuter_tanlasin(doska):
    bosh_raqamlar = (bosh_maydonlar(doska))
    raqam = choice(bosh_raqamlar)
    for row in range(3):
        for col in range(3):
            if doska[row][col] == raqam:
                doska[row][col] = "x"

    # print(raqam)

golib = 0
doska = bosh_doska_hosil_qil()
doskani_korsat(doska)       
while(bosh_maydonlar(doska) != []):
    
    foydalanuvchi_tanlasin(doska)
    if golib_bormi(doska, '0'):
        print("Siz yutdingiz!")
        golib = 1
        break
    print()
    # doskani_korsat(doska)
    print()
    kompyuter_tanlasin(doska)
    doskani_korsat(doska)
    if golib_bormi(doska, 'x'):
        print("Kompyuter yutdi!")
        golib =1
        break
    
doskani_korsat(doska)   
if golib==0:
    print("Durrang bo'ldi!")