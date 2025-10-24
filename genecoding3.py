"""
Lab 4 Part 3 - Evolution Trial Simulator
Compares DNA chains and choose the most viable ones
Author: Saad Siddiqui
When: October 22, 2025
"""

def read_dna(filename):
    """
    Choose a .txt file and extract data. 
    Returns a list called "text"
    """

    text = []
    file = open(filename, 'r')
    for line in file:
        line = line.strip()
        if line and line != "ERROR": # This line make sure that the line is neither an empty string nor is it ERROR
            text.append(line)
    file.close()
    return text

def shuffle(cleaned_dna):
    """
    Split cleaned_dna in half and then put into new_dna in a different order
    Returns new_dna, which is a list
    """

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
    """
    Modifies shuffled_dna based on num_strands
    Returns strands, which is a list
    """

    if num_strands == 1:
        return shuffled_dna.pop(-1)
    elif num_strands > 1:
        strands = []
        for n in range(num_strands):
            strands.append(shuffled_dna.pop(-1))
        return strands

def strand_stability(dna_strand):
    """
    Decide on the stability value based on the starting letter of dna_strand
    Returns strand_value, which is an int
    """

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
    """
    Determine the stability value of the given dna_chain
    Returns total_stability, which is an int
    """

    total_stability = 0
    for n in range(len(dna_chain)):
        stability = strand_stability(dna_chain[n])
        total_stability = total_stability + stability
    return total_stability

def needs_mutation(dna_chain):
    """
    Determines whether or not the given dna_chain should be mutated
    Returns either the boolean True or False
    """
    
    chain_value = chain_stability(dna_chain)
    if chain_value < 10:
        return True
    else:
        return False
    
def mutate_chain(dna_chain, shuffled_dna):
    """
    Determines, based on given info, whether a mutation of DNA is required, and performs the mutation
    """
    requires_mutation = needs_mutation(dna_chain)
    if requires_mutation == True and len(shuffled_dna) > 0:
        num_strands = 1
        new_strand = select_strands(shuffled_dna, num_strands)
        if type(new_strand) == str:
            dna_chain.append(new_strand)
        elif type(new_strand) == list:
            dna_chain.extend(new_strand)

def compare_chains(chain_1, chain_2):
    """
    Compares the given chain_1 and chain_2 to see which one wins, based on the criteria
    Returns a string declaring the outcome of the comparison
    """

    chain_1_stability = chain_stability(chain_1)
    chain_2_stability = chain_stability(chain_2)
    if chain_1_stability > 14 and chain_2_stability > 14:
        return("Both are unstable.\n")
    elif chain_1_stability > 14:
        return("Chain 1 wins.\n")
    elif chain_2_stability > 14:
        return("Chain 2 wins.\n")
    else: # neither is greater than 14
        if chain_1_stability > chain_2_stability:
            return("Chain 1 wins.\n")
        elif chain_2_stability > chain_1_stability:
            return("Chain 2 wins.\n")
        else:
            return("Tie!")

def main():
    filename = input("Enter a filename: ")
    cleaned_dna = read_dna(filename)
    shuffled_dna = shuffle(cleaned_dna)

    while len(shuffled_dna) > 6:    # to keep creating chains until there are less than 6 strands left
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
        print(compare_chains(chain_1, chain_2))

main()