import random
import string


def generate_password():
    length= int(input("Enter the desired password length: ").strip())
    include_uppercase=input("Include uppercase letters? (yes/no): ").strip().lower()
    include_digits=input("Include digits? (yes/no): ").strip().lower()
    include_special=input("Inlude special characters? (yes/no): ").strip().lower()

    if length<4:
        print("Password length must be at least 4 characters. ")
        return                                                  #if length is less than 4 than the program end no line under this not work.

    lower= string.ascii_lowercase
    uppercase= string.ascii_uppercase if include_uppercase=="yes" else ""
    special=string.punctuation if include_special=="yes" else ""
    digets=string.digits if include_digits =="yes" else ""

    all_characters = lower+uppercase+special+digets
    
    required_characters=[]
    if include_uppercase=="yes":
        required_characters.append(random.choice(uppercase))
    if include_digits=="yes":
        required_characters.append(random.choice(digets))
    if include_special=="yes":
        required_characters.append(random.choice(special))


    remaining_length=length-len(required_characters)

    for _ in range(remaining_length):
        required_characters.append(random.choice(all_characters))


    random.shuffle(required_characters)
    password =required_characters
    ste_possword= "".join(password)  # This comvert list to string and the preimeter we give in between "" is come bettwen all the values in list.
    return ste_possword



possword=generate_password()
print(possword)

















#college useer preferences
#length
#uppercase
#special
#digiis