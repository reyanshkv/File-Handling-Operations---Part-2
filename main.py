with open('Codingal.txt', 'w') as file:
    file.wite("Hi! I am Penguin and I am 1 year old.")
    file.close()

with open('Codingal.txt', 'r') as file:
    data = file.readlines()
    print("Words in ths file are...")
    for line in data:
        word = line.split()
        print (Word)
file.close()