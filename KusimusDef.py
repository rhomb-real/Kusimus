import os
import glob
import random
vas = []
kus = []
testitud = []

def andmete_lugemine_failidest(vas: list, kus: list, testitud: list):
    """
    Reads data from files
    """
    data=list(input("Create list of data to append: "))
    choice=input("Choose data to append: 1: kusimused, 2: vastused")
    if choice == 1:
        kus.append(data)
        with open(kusimused.txt, "a", encoding="utf-8") as f:
            f.write(kus)
            f.close
    if choice == 2:
        vas.append(data)
        with open(vastused.txt, "a", encoding="utf-8") as f:
            f.write(vas)
            f.close
    else:
        print("What?")
    n=len(kus)
 
def testimine(N: int, M: int):
    N = random.randint(1, len(kus))
    M = random.randint()
    takers = []
    losers = []
    correctlist = []
    for M in loop():
        nimi = input("User nimi on: ")
        for N in loop():
            correct = 0
            question = random.randint(1, len(kus))
            answer = input(f"{nimi}, what is the answer to {kus[question]? ")
            if answer == vas[question]:
              correct += 1
              print("Oige!")
              kus.remove[question]
              vas.remove[question]
            else:
              print("Vale...")
              kus.remove[question]
              vas.remove[question]
            if correct > 50 % N:
               print("Pass!")
               takers.append(nimi)
               correctlist.append(correct)
            else:
               print("Fail...")
               takers.append(nimi)
               losers.append(nimi)
               correctlist.append(correct)
    
    pass
def andmete_salvestamine_failidesse(oiged, valed, koik, loserlist: string, winnerlist: string):
    takers.sort()
    losers.sort()
    for i in takers():
        oiged.write(f"{i} on correct[i] õiged")
    for i in losers():
        valed.write(f"{losers}")
    pass

def emaili_saatmine():

    pass

def küsimuste_lisamine():
    pass
