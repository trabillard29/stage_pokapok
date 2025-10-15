#training program
import random

# region part 1
nom = "Rabillard Adrian"
prenom = "Thomas"
age = 14
print(f"Bonjour, je m'appelle {prenom} {nom} et j'ai {age} ans.")

# region guess game 
print ("le jeu devine le nombre ")

nombre = int( (random.random()*100) // 1)
print ("guess the number")
reponse = int(input())
count = 1


while reponse!= nombre:
   
    if reponse> nombre:
        print(f"{reponse} is too big") 

    if reponse< nombre:
        print(f"{reponse} is too small")

    if reponse == nombre:
        print("well done, you guessed the number!")
    
    print(f"guess the number")
    reponse = int(input())
    count = count +1

print (f"your score is {count}")
print (f"the number was {nombre} ") 