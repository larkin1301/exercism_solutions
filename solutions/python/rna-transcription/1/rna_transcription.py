"""Module to determine RNA sequence given a DNA sequence."""

def to_rna(dna_strand):
    """Return RNA based on given DNA."""
    rna_strand = ""
    sequence_map = {
        "G": "C",
        "C": "G",
        "T": "A",
        "A": "U",
    }
    
    for letter in dna_strand:
        rna_strand += sequence_map[letter]
    
    return rna_strand
