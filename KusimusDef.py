import os
import glob
import random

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
              print("Correct!")
              kus.remove[question]
              vas.remove[question]
            else:
              print("Wrong...")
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
