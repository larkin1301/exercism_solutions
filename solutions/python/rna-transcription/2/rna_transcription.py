"""Module to determine RNA sequence given a DNA sequence."""

def to_rna(dna_strand):
    """Return RNA based on given DNA."""
    sequence_map = str.maketrans("GCTA", "CGAU")
    return dna_strand.translate(sequence_map)
