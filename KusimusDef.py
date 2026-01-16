import os
import glob

def andmete_lugemine_failidest(vas: list, kus: list, testitud: list):
    """
    Reads data from files
    """
    data=list(input("Create list of data to append: "))
    choice=input("Choose data to append: 1: kusimused, 2: vastused, 3: testitud")
    if choice == 1:
        kus.append(data)
    if choice == 2:
        vas.append(data)
    if choice == 3:
        testitud(data)
    else:
        print("What?")
    n=len(kus)
    pass

def andmete_salvestamine_failidesse(vas: list, kus: list, testitud: list):
   
    pass

def testimine():
    pass

def emaili_saatmine():
    pass

def küsimuste_lisamine():
    pass
