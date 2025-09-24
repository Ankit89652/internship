import string
import random

if __name__ == "__main__":  
    s1 = string.ascii_lowercase
    s2 = string.ascii_uppercase
    s3 = string.digits
    s4 = string.punctuation

    try:
        plen = int(input("Enter password length:\n"))
        if plen < 4:
            print("Password length should be at least 4 for better security.")
        else:
            
            s = []
            s.extend(s1)
            s.extend(s2)
            s.extend(s3)
            s.extend(s4)

            
            password = [
                random.choice(s1),
                random.choice(s2),
                random.choice(s3),
                random.choice(s4)
            ]

            
            if plen > 4:
                password += random.choices(s, k=plen - 4)

            
            random.shuffle(password)

            
            print("Your generated password is:")
            print("".join(password))
    except ValueError:
        print("Please enter a valid number.")
