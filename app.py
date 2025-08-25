#1 import raindom module
import random

#2 create subject

subject = [
    "hakla sarukh",
    "narandra modi",
    "mamta di"
    "amith kaka",
    "virat",
    "rohit",
    "dhoni",
    "hardik",
    "salman"

]
action = [
    " lonches",
    " cansils",
    " dance with",
    " eats",
    " order",
    " salibrate"

]
placess_thinks = [
    " at red fort",
    " in pombi local",
    " a plate of samosa",
    " inside parlament",
    " at gangu ghat"
]

while True:
   
   subjec= random.choice(subject)
   actio = random.choice(action)
   placess_think = random.choice(placess_thinks)

   prin = f"breaking news :{subjec} {actio} {placess_think}"
   print("\n"+ prin)

   userinput = input("\ndoyou want to another headline(yes/no):").strip().lower()
   if userinput == "no":
      break
        
print("\ngood by")