# NOTES CLEANER
# Topics: read(n) | readlines() \ Loop Through File | Filter Lines
# Part 1 -- Sneak Peek
n = int(input("How many characters to preview?"))
file = open(r"C:\Users\JAGDISH-PC\Desktop\Jagdish codingal\Python\condingal.txt" , "r")
print(file.read(n))
file.close()
# PART 2 -- All Lines as a List
file = open(r"C:\Users\JAGDISH-PC\Desktop\Jagdish codingal\Python\condingal.txt" , "r")
lines = file.readlines()
file.close()
print("Total lines:", len(lines))
for i in range(len(lines)):
    print(i + 1, "->",)