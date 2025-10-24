"""
Lab 4 Part 2 - Viability Assessment
Adjusts dna_chain to produce the most viabile DNA strands
Author: Saad Siddiqui
When: October 22, 2025
"""

def read_dna(filename):
    text = []
    file = open(filename, 'r')
    for line in file:
        line = line.strip()
        if line and line != "ERROR":
            text.append(line)
    file.close()
    return text

def shuffle(cleaned_dna):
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
    if num_strands == 1:
        return shuffled_dna.pop(-1)
    elif num_strands > 1:
        strands = []
        for n in range(num_strands):
            strands.append(shuffled_dna.pop(-1))
        return strands

def strand_stability(dna_strand):
    if dna_strand[0] == "U":
        strand_value = 2
    elif dna_strand[0] == "C":
        strand_value = 3
    elif dna_strand[0] == "A":
        strand_value = 4
    elif dna_strand[0] == "G":
        strand_value = 5
    return strand_value

def chain_stability(dna_chain):
    total_stability = 0
    for n in range(len(dna_chain)):
        stability = strand_stability(dna_chain[n])
        total_stability = total_stability + stability
    return total_stability

def needs_mutation(dna_chain):
    chain_value = chain_stability(dna_chain)
    if chain_value < 10:
        return True
    else:
        return False

def mutate_chain(dna_chain, shuffled_dna):
    requires_mutation = needs_mutation(dna_chain)
    if requires_mutation == True and len(shuffled_dna) > 0:
        num_strands = 1
        new_strand = select_strands(shuffled_dna, num_strands)
        if type(new_strand) == str:
            dna_chain.append(new_strand)
        elif type(new_strand) == list:
            dna_chain.extend(new_strand)

def main():
    filename = input("Enter a filename: ")
    cleaned_dna = read_dna(filename)
    shuffled_dna = shuffle(cleaned_dna)

    # Create chain 1
    num_strands = 3
    chain_1 = select_strands(shuffled_dna, num_strands)
    # Create chain 2
    num_strands = 3
    chain_2 = select_strands(shuffled_dna, num_strands)
    print("Chain 1 before: " + str(chain_1))
    print("Chain 2 before: " + str(chain_2))
    mutate_chain(chain_1, shuffled_dna)
    mutate_chain(chain_2, shuffled_dna)
    print("Chain 1 after: " + str(chain_1))
    print("Chain 2 after: " + str(chain_2))

main()
