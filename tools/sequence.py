from Bio import SeqIO
from Bio.SeqUtils import gc_fraction
from io import TextIOWrapper

def analyze_sequence(file):

    try:

        text_file = TextIOWrapper(file.stream, encoding="utf-8")

        record = SeqIO.read(text_file, "fasta")

        sequence = record.seq

        return {
            "success": True,
            "id": record.id,
            "length": len(sequence),
            "sequence": str(sequence),
            "A": sequence.count("A"),
            "T": sequence.count("T"),
            "G": sequence.count("G"),
            "C": sequence.count("C"),
            "gc": round(gc_fraction(sequence) * 100, 2),
            "complement": str(sequence.complement()),
            "reverse": str(sequence.reverse_complement()),
            "rna": str(sequence.transcribe()),
            "protein": str(sequence.translate())
        }

    except Exception as e:

        return {
            "success": False,
            "message": str(e)
        }