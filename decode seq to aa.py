from aa import codontab
# This imports the codon dict from the same folder

print("Insert the sequence to analyze:") # Ask for sequence
seq = str(input()).upper()

ini = range(0, len(seq), 3)
cods = [seq[i: i+3] for i in ini] # Divide input into codons - each three characters

countedcods = {}
countedaa = {} # Two dicts, one for codons and one for aminoacids. Counting both

for cod in cods: # For each codon in the sequence (already divided)
    if cod in codontab: # Check for codon in the codontab dict

        countedcods[cod] = countedcods.get(cod, 0) + 1 # Adding +1 to the codon count

        aminoacid = codontab[cod] # This is so we can fetch the value instead of the key
        countedaa[aminoacid] = countedaa.get(aminoacid, 0) + 1 # Adding +1 to the aminoacid count. Same thing as before
        
print(countedcods)
print(countedaa)