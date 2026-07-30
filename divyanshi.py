import time
import os

def type_writer(text, speed=0.05):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(speed)
    print()

os.system("cls") 

lines = [
    "✨ A Special Message ✨",
    "",
    "Dear Divyanshi,",
    "",
    "Har muskaan mein tera hi chehra nazar aata hai...",
    "Har dua mein tera hi naam aata hai...",
    "",
    "Chand bhi sharma jaaye teri muskaan dekh kar,",
    "Phool bhi khil uthe tera naam sun kar.",
    "",
    "Agar mohabbat ek kitaab hoti,",
    "Toh har panne par sirf tera hi zikr hota.",
    "",
    "Na chaand chahiye, na taare chahiye,",
    "Bas teri ek pyari si smile hamesha chahiye. ❤️",
    "",
    "🌹 Thank You 🌹"
]

for line in lines:
    type_writer(line, 0.02)
    time.sleep(0.8)
    