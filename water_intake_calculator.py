goal = 3 
klaas = int(input("Mitu klaasi oled vett jonud?:"))
joonud_liitrid = klaas * 0.25
percent = (klaas/goal) * 100
print(f"{percent}%")
if percent < 50:
     print("Joo rohkem vett, keha vajab seda!")
elif percent < 100:
     print("Tubli, jätka samas vaimus!")
else: 
     print("Palju õnne, vb peaksid vähem jooma!")