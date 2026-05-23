Screen_Width = 1000
Screen_Height = 650

def DisplayIsaacPosition(x:int, y:int) -> None:
    import os
    print(f"X:{x}/Y:{y}")
    os.system('cls')