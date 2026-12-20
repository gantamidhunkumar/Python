SECRET_PIN = 4321
MAX_TRIES = 3
tries = 0 

while tries < MAX_TRIES:
    try:
        entry = input("Enter numeric PIN: ")
        if len(entry) > 8:
            raise ValueError("input too long")
        pin = int(entry)
    except ValueError:
        tries += 1
        print("INVALID input. Digits only.",MAX_TRIES - tries, "tries left")
        continue
       execpt (EOFError, keyboardInteruppte):
         print("Input cancelled")
         break

         if pin == SCERET_PIN:
            print("Access granted")
            breaktries += 1
            print("Wrong PIN.", MAX_TRIES - tries, "tries left")
            else:
                print("Account locked")       