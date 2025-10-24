"""
Process and convert DNA strands into DNA chains.
Author: Saad Siddiqui
When: October 22, 2025
"""

def read_dna(filename):
    # Choose a .txt file and extract data
    text = []
    file = open(filename, 'r')
    for line in file:
        line = line.strip()
        if line and line != "ERROR": # This line make sure that the line is neither an empty string nor is it ERROR
            text.append(line)
    file.close()
    return text

def shuffle(cleaned_dna):
    # Split cleaned_dna in half and then put into new_dna in a different order
    midpoint = len(cleaned_dna) // 2
    left = cleaned_dna[:midpoint]
    right = cleaned_dna[midpoint:]
    new_dna = []

    while left or right:
        if left:
            new_dna.append(left.pop())
        if right:
            new_dna.append(right.pop())

    return new_dna


def select_strands(shuffled_dna, num_strands):
    # Modifies shuffled_dna based on num_strands
    if num_strands == 1:
        return shuffled_dna.pop(-1)
    elif num_strands > 1:
        strands = []
        for n in range(num_strands):
            strands.append(shuffled_dna.pop(-1))
        return strands

    
def main():
    filename = input("Enter a filename: ")
    cleaned_dna = read_dna(filename)
    shuffled_dna = shuffle(cleaned_dna)
    num_strands = 6
    dna_chain = select_strands(shuffled_dna, num_strands)
    print(dna_chain)

main()