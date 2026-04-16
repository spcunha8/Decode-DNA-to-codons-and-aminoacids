from aa import codontab
# This imports the codon dict from the same folder

print("Insert below the sequence to analyze. Reading will start from the first letter") # Ask for sequence

# This whole loop checks the lenght of the given sequence. If it isn't a multiple of 3, gives the choice to 1) still read, 2) retry and 3) quit
while True:
    seq = str(input()).upper()

    if len(seq) % 3 == 0:
        print(f"Sequence lenght: {len(seq)}. Codons: {(len(seq))//3}.")
        break
    else:
        inc = str(input(f"\nThe sequence has an incomplete codon (lenght isn't a multiple of 3).\nInput your choice below\n\n1) Still read\n2) Retry\n(If other, terminate)\n"))
        if inc == "1":
            print(f"Sequence lenght: {len(seq)}. Codons: {(len(seq))//3}.")
            break
        elif inc == "2":
            print("Reinsert the sequence:")
        else:
            print("Script terminated")
            quit()

ini = range(0, len(seq), 3) # Gets the correct length of each codon
cods = [seq[i: i+3] for i in ini] # Divide input into codons so they can be read later

countedcods = {}
countedaa = {} # Two dicts, one for codons and one for aminoacids. It counts both

for cod in cods: # For each codon in the sequence (already divided)
    if cod in codontab: # Check for codon in the codontab dict

        countedcods[cod] = countedcods.get(cod, 0) + 1 # Adding +1 to the codon count

        aminoacid = codontab[cod] # Fetches the value instead of the key
        countedaa[aminoacid] = countedaa.get(aminoacid, 0) + 1 # Adding +1 to the aminoacid count. Same thing as before
        
print(countedcods)
print(countedaa)
