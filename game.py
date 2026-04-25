import random

def start_game():
    print("="*30)
    print(" SONNI TOPISH O'YINI ")
    print("="*30)
    
    # 1 dan 100 gacha tasodifiy son tanlaymiz
    tasodifiy_son = random.randint(1, 100)
    urinishlar = 0
    
    print("Men 1 dan 100 gacha son o'yladim. Uni topa olasizmi?")

    while True:
        try:
            taxmin = int(input("\nSonni kiriting: "))
            urinishlar += 1

            if taxmin < tasodifiy_son:
                print("Kattaroq son ayting... ⬆️")
            elif taxmin > tasodifiy_son:
                print("Kichikroq son ayting... ⬇️")
            else:
                print(f"\nTabriklayman! 🎉 Siz {urinishlar} ta urinishda topdingiz!")
                break
        except ValueError:
            print("Iltimos, faqat son kiriting!")

if __name__ == "__main__":
    start_game()
    input("\nOyinni yopish uchun Enter bosing...")