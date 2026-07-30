import time


pink = "\033[95m"
blue = "\033[94m"
green = "\033[92m"
yellow = "\033[93m"
red = "\033[91m"
reset = "\033[0m"

def typing(text, color):
    print(color, end="")
    for letter in text:
        print(letter, end="", flush=True)
        time.sleep(0.05)
    print(reset)

# Birthday animation
typing("🎉✨ WELCOME TO A SPECIAL DAY ✨🎉", pink)
time.sleep(1)

typing("🎂🎈 HAPPY BIRTHDAY MY BEST FRIEND! 🎈🎂", yellow)
time.sleep(1)

typing("💙 You are not just my friend...", blue)
typing("🌟 You are my family by heart! 🌟", green)

time.sleep(1)

typing("😊 Thank you for all the laughs,", blue)
typing("🤝 all the memories, and all the support.", green)

time.sleep(1)

typing("🚀 May your dreams become reality,", yellow)
typing("🏆 may success always follow you.", pink)

time.sleep(1)

typing("🎁 Keep smiling, keep shining,", blue)
typing("❤️ and stay the amazing person you are!", red)

time.sleep(1)

typing("🥳🎂 ONCE AGAIN... HAPPY BIRTHDAY! 🎂🥳", yellow)