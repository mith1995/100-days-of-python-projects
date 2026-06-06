#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp

def save_file(file_name, text):
    with open(f"./Output/ReadyToSend/{file_name}.txt", "w") as f:
        f.write(text)

with open("./Input/Names/invited_names.txt", "r") as file:
    names = file.readlines()

with open("./Input/Letters/starting_letter.txt", "r") as l:
    letter = l.read()

for name in names:
    invited_letter = letter.replace("[name]", name.strip())
    save_file(name.strip(), invited_letter)