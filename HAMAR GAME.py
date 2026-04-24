import random 

def GAMES(Select,out):
    if Select  == out:
        print(" VERY BAD 💩 , Apne kuch nhi jeeta h because Tera BRO aur tera same Select h")
    elif (Select=="STONE" and out=="KAGAZ") or (Select=="KAGAZ" and out=="KENCHI") or (Select=="KENCHI" and out=="STONE"):
        print(f"👽 TERA H {Select} aur Tera BRO ka h {out}. SHIT YOU FAIL ")
    else:
        print(f"😍 TERA Ha {Select} aur Tera BRO ka h {out}. SEXY YOU WIN  ")

def game():
    WIKALP=["KAGAZ","KENCHI","STONE"]

    while True:
        BRO_output=random.choice(WIKALP)
        print("\n")
        print("*"*50)
        print(" ! TOHAR SWAGAT BA HUMARA GAME MA !     ")
        print("*"*50)
        print(" KHELA KA BAA TAH AAPAN WIKALP BATAWA 😁 ")
        print("KHELA KA NA RAHE TAB KAHE AAYA , GHAR JAA 😒 ")


        Select=input("Input batawa jaldi  ").strip().upper()
        if Select in WIKALP:
            GAMES(Select,BRO_output)
        elif Select=="🫦":
            break
        else:
            print("TU BABUA HIMACHALI  LAGA TARRA 🤣")
game()