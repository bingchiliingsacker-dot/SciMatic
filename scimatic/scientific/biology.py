"""Biological utilities for SciMatic."""

from itertools import product
from pathlib import Path
import sys
from ..utils.csv import CSV
from .._logger import log


def _default_path() -> Path:
    if sys.platform == 'win32':
        return Path.home() / 'Downloads'

    if sys.platform == 'android' or Path('/storage/emulated/0').exists():
        return Path('/storage/emulated/0') / 'Download'

    # Linux/macOS: honor XDG if set, else fall back to ~/Downloads
    import os
    xdg = os.environ.get('XDG_DOWNLOAD_DIR')
    return Path(xdg) if xdg else Path.home() / 'Downloads'


PATH = _default_path()
PATH.mkdir(parents=True, exist_ok=True)


class PunnettSquare:
    """Represent and analyze a Punnett square stored in a CSV file."""

    def __init__(
        self,
        file: str,
        stderr: bool = False
    ):
        if Path(file).suffix.lower() != '.csv':
            if stderr:
                log._stderr(
                    '💥 SciMatic failed [Scm-E0009].',
                    '☝️ Reason: File suffix is not a .csv file format.',
                    '💡 Tip: Use a .csv file format with the template: [["", "a", "A"], ["b", "", ""], ["B", "", ""]] '
                    'where each list inside the matrix is a row and each outer comma is a newline.',
                    '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0009%5D.md'
                )
            raise ValueError('PunnettSquare class requires a .csv file. If you cannot figure out what went wrong, set stderr=True.')

        self.csv = CSV(file)

    def cross(
        self
    ):
        # TODO: Implement CSV validation before crossing.
        raw = self.csv.read()
        processed = self.csv.deserialize(raw)

        special = {'i', 'I^A', 'I^B'}

        for j in range(1, len(processed)):
            for i in range(1, len(processed[j])):
                a1 = processed[0][i]
                a2 = processed[j][0]

                if a1 in special or a2 in special:
                    if a1 == 'i' and a2 == 'i':
                        gene = 'ii'
                    elif a1 == 'I^A' and a2 == 'I^A':
                        gene = 'I^AI^A'
                    elif a1 == 'I^B' and a2 == 'I^B':
                        gene = 'I^BI^B'
                    elif {a1, a2} == {'I^A', 'i'}:
                        gene = 'I^Ai'
                    elif {a1, a2} == {'I^B', 'i'}:
                        gene = 'I^Bi'
                    elif {a1, a2} == {'I^A', 'I^B'}:
                        gene = 'I^AI^B'
                    else:
                        gene = ''.join(sorted([a1, a2]))

                else:
                    gene = ''.join(sorted([a1, a2]))

                self.csv.replace_cell(
                    (i, j),
                    gene
                )

    def genotype_ratio(
        self,
        stdout: bool = False
    ) -> dict:

        raw = self.csv.read()
        processed = self.csv.deserialize(raw)

        hashmap = {}

        for j in range(1, len(processed)):
            for i in range(1, len(processed[j])):
                genotype = processed[j][i]
                hashmap[genotype] = hashmap.get(genotype, 0) + 1

        if stdout:
            log._stdout(hashmap)
        return hashmap

    def phenotype_ratio(
        self,
        dominant: dict | None = None,
        recessive: dict | None = None,
        blood_type: bool = False,
        stdout: bool = False,
        stderr: bool = False
    ) -> dict:
        if (dominant is None or recessive is None) and not blood_type:
            if stderr:
                log._stderr(
                    '💥 SciMatic failed [Scm-E0010]',
                    '☝️ Reason: Dictionary `dominant` and `recessive` are required dictionaries.',
                    '💡 Tip: Either give them items corresponding to the table. Or if you are working with the ABO type case, '
                    'set blood_type to True.',
                    '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0010%5D.md'
                )
            raise ValueError(
                'PhenotypeRatio requires a dominant and recessive dictionary. '
                'If you cannot figure out what went wrong, set stderr=True.'
            )
        raw = self.csv.read()
        processed = self.csv.deserialize(raw)

        hashmap = {}

        for j in range(1, len(processed)):
            for i in range(1, len(processed[j])):
                gene = processed[j][i]

                if blood_type:
                    if gene in {'I^Ai', 'I^AI^A'}:
                        trait = 'A'
                    elif gene in {'I^Bi', 'I^BI^B'}:
                        trait = 'B'
                    elif gene == 'I^AI^B':
                        trait = 'AB'
                    elif gene == 'ii':
                        trait = 'O'
                    else:
                        if stderr:
                            log._stderr(
                                '💥 SciMatic failed [Scm-E0011].',
                                '☝️ Reason: Invalid BloodType.',
                                '💡 Tip: New to Punnett squares or need a refresher? Watch this video before using PunnettSquare: '
                                'https://www.youtube.com/watch?v=WFjlPemOmFY',
                                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0011%5D.md',
                                is_keter=True
                            )

                        raise ValueError(f'Invalid blood_type genotype: {gene}. If you cannot figure out what went wrong, set stderr=True.')

                else:
                    if gene[0].isupper():
                        try:
                            trait = dominant[gene[0]]
                        except KeyError as exc:
                            if stderr:
                                log._stderr(
                                    '💥 SciMatic failed [Scm-E0010].',
                                    '☝️ Reason: Dictionary `dominant` does not have a full list of all possible genes.',
                                    '💡 Tip: Try giving every uppercased allele (Called dominant alleles in biology) a specific trait.',
                                    '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0010%5D.md'
                                )

                            raise KeyError(f'Key {gene[0]} is not found: {dominant}. If you cannot figure out what went wrong, set stderr=True.') from exc
                    else:
                        try:
                            trait = recessive[gene[0]]
                        except KeyError as exc:
                            if stderr:
                                log._stderr(
                                    '💥 SciMatic failed [Scm-E0010].',
                                    '☝️ Reason: Dictionary `recessive` does not have a full list of all possible genes.',
                                    '💡 Tip: Try giving every lowercased allele (Called recessive alleles in biology) a specific trait.',
                                    '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0010%5D.md'
                                )
                            raise KeyError(f'Key {gene[0]} is not found: {recessive}') from exc

                hashmap[trait] = hashmap.get(trait, 0) + 1

        if stdout:
            log._stdout(hashmap)
        return hashmap

    def probability(
        self,
        genotype: str,
        stdout: bool = False
    ) -> float:
        raw = self.csv.read()
        processed = self.csv.deserialize(raw)

        favorable_outcomes = 0
        number_of_outcomes = 0

        for j in range(1, len(processed)):
            for i in range(1, len(processed[j])):
                if processed[j][i] == genotype:
                    favorable_outcomes += 1
                number_of_outcomes += 1

        probability = (
            favorable_outcomes / number_of_outcomes
            if number_of_outcomes
            else 0.0
        )

        if stdout:
            log._stdout(f'Probability of {genotype}: {probability:.0%}')

        return probability


class DNA:
    """Represent and manipulate DNA sequences."""

    def __init__(self, strand: str):
        """Initialize a DNA sequence."""
        self.strand = strand.upper()

    def complement(
        self,
        max_iterations: int = 1_000_000,
        reverse_comp: bool = False,
        stdout: bool = False,
        stderr: bool = False
    ) -> set:
        """Generate possible complementary DNA sequences."""
        base = {
            'A': 'T',
            'T': 'A',
            'C': 'G',
            'G': 'C'
        }
        ambiguity = {
            'R': {'A', 'G'},
            'Y': {'C', 'T'},
            'S': {'G', 'C'},
            'W': {'A', 'T'},
            'K': {'G', 'T'},
            'M': {'A', 'C'},
            'B': {'C', 'G', 'T'},
            'D': {'A', 'G', 'T'},
            'H': {'A', 'C', 'T'},
            'V': {'A', 'C', 'G'},
            'N': {'A', 'C', 'G', 'T'}
        }

        choices = []

        for s in self.strand:
            if s in ambiguity:
                choices.append(ambiguity[s])
            elif s in base:
                choices.append({base[s]})
            else:
                if stderr:
                    valid = ', '.join((*base.keys(), *ambiguity.keys()))
                    log._stderr(
                        '💥 SciMatic failed [Scm-E0012].',
                        '☝️ Reason: The DNA strand contains invalid nucleotides.',
                        f'💡 Tip: You must follow the IUPAC nucleotide code: {valid}',
                        '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0012%5D.md'
                    )

                raise ValueError(
                    'Invalid IUPAC nucleotide code. '
                    'If you cannot figure out what went wrong, set stderr=True.'
                )

        possibilities = 1

        for choice in choices:
            possibilities *= len(choice)

        if possibilities > max_iterations:
            if stderr:
                log._stderr(
                    '💥 SciMatic failed [Scm-E0013].',
                f'☝️ Reason: DNA strand would produce {possibilities:,} possible sequences. So it is stopped early.',
                    '💡 Tip: Either you set max_iterations parameter to a higher value (not recommended for low-end devices), '
                'or you set the DNA strand in a way that the program only has to calculate a few times (recommended).',
                    '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0013%5D.md'
                )

            raise ValueError('Too many possible DNA sequences. If you cannot figure out what went wrong, set stderr=True.')

        output = {
            ''.join(combo)
            for combo in product(*choices)
        }

        if reverse_comp:
            output = {
                ''.join(
                    {
                        'A': 'T',
                        'T': 'A',
                        'C': 'G',
                        'G': 'C'
                    }[base]
                    for base in o[::-1]
                )
                for o in output
            }

        if stdout:
            log._stdout(output)

        return output

    def DNA_to_mRNA(
            self,
            template: bool = False,
            max_iterations: int = 1_000_000,
            reverse_comp: bool = False,
            stdout: bool = False,
            stderr: bool = False
    ) -> set:
        """Transcribe DNA into mRNA."""
        template_nucleotide = {
            'A': 'U',
            'T': 'A',
            'C': 'G',
            'G': 'C',
            'R': 'Y',
            'Y': 'R',
            'S': 'S',
            'W': 'W',
            'K': 'M',
            'M': 'K',
            'B': 'V',
            'D': 'H',
            'H': 'D',
            'V': 'B',
            'N': 'N'
        }

        coding = {
            'A': 'A',
            'T': 'U',
            'C': 'C',
            'G': 'G',
            'R': 'R',
            'Y': 'Y',
            'S': 'S',
            'W': 'W',
            'K': 'K',
            'M': 'M',
            'B': 'B',
            'D': 'D',
            'H': 'H',
            'V': 'V',
            'N': 'N'
        }

        choices = []

        for s in self.strand:
            if template:
                try:
                    choices.append({template_nucleotide[s]})
                except KeyError as exc:
                    if stderr:
                        log._stderr(
                            '💥 SciMatic failed [Scm-E0012].',
                            '☝️ Reason: The DNA strand contains invalid nucleotides.',
                            f'💡 Tip: You must follow the IUPAC nucleotide code: {template_nucleotide}',
                            '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0012%5D.md'
                        )

                    raise ValueError(
                        'Invalid IUPAC nucleotide code. '
                        'If you cannot figure out what went wrong, set stderr=True.'
                    ) from exc
            else:
                try:
                    choices.append({coding[s]})
                except KeyError as exc:
                    if stderr:
                        log._stderr(
                            '💥 SciMatic failed [Scm-E0012].',
                            '☝️ Reason: The DNA strand contains invalid nucleotides.',
                            f'💡 Tip: You must follow the IUPAC nucleotide code: {coding}',
                            '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0012%5D.md'
                        )

                    raise ValueError(
                        'Invalid IUPAC nucleotide code. '
                        'If you cannot figure out what went wrong, set stderr=True.'
                    ) from exc

        possibilities = 1

        for choice in choices:
            possibilities *= len(choice)

        if possibilities > max_iterations:
            if stderr:
                log._stderr(
                    '💥 SciMatic failed [Scm-E0013].',
                    f'☝️ Reason: DNA strand would produce {possibilities:,} possible sequences. So it is stopped early.',
                    '💡 Tip: Either you set max_iterations parameter to a higher value (not recommended for low-end devices), '
                    'or you set the DNA strand in a way that the program only has to calculate a few times (recommended).',
                    '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0013%5D.md'
                )

            raise ValueError('Too many possible DNA sequences. If you cannot figure out what went wrong, set stderr=True.')

        output = {
            ''.join(combo)
            for combo in product(*choices)
        }

        if reverse_comp:
            rna_complement = {
                'A': 'U',
                'U': 'A',
                'C': 'G',
                'G': 'C',
                'R': 'Y',
                'Y': 'R',
                'S': 'S',
                'W': 'W',
                'K': 'M',
                'M': 'K',
                'B': 'V',
                'D': 'H',
                'H': 'D',
                'V': 'B',
                'N': 'N'
            }

            output = {
                ''.join(
                    rna_complement[base]
                    for base in o[::-1]
                )
                for o in output
            }

        if stdout:
            log._stdout(output)

        return output

    def DNA_to_protein(
            self,
            template: bool = False,
            start_codon: bool = False,
            stdout: bool = False
    ) -> set:
        """Translate DNA into a protein sequence."""
        mrnas = self.DNA_to_mRNA(
            template=template
        )

        genetic_code = {
            'UUU': 'F', 'UUC': 'F', 'UUA': 'L', 'UUG': 'L',
            'UCU': 'S', 'UCC': 'S', 'UCA': 'S', 'UCG': 'S',
            'UAU': 'Y', 'UAC': 'Y', 'UAA': None, 'UAG': None,
            'UGU': 'C', 'UGC': 'C', 'UGA': None, 'UGG': 'W',

            'CUU': 'L', 'CUC': 'L', 'CUA': 'L', 'CUG': 'L',
            'CCU': 'P', 'CCC': 'P', 'CCA': 'P', 'CCG': 'P',
            'CAU': 'H', 'CAC': 'H', 'CAA': 'Q', 'CAG': 'Q',
            'CGU': 'R', 'CGC': 'R', 'CGA': 'R', 'CGG': 'R',

            'AUU': 'I', 'AUC': 'I', 'AUA': 'I', 'AUG': 'M',
            'ACU': 'T', 'ACC': 'T', 'ACA': 'T', 'ACG': 'T',
            'AAU': 'N', 'AAC': 'N', 'AAA': 'K', 'AAG': 'K',
            'AGU': 'S', 'AGC': 'S', 'AGA': 'R', 'AGG': 'R',

            'GUU': 'V', 'GUC': 'V', 'GUA': 'V', 'GUG': 'V',
            'GCU': 'A', 'GCC': 'A', 'GCA': 'A', 'GCG': 'A',
            'GAU': 'D', 'GAC': 'D', 'GAA': 'E', 'GAG': 'E',
            'GGU': 'G', 'GGC': 'G', 'GGA': 'G', 'GGG': 'G'
        }

        proteins = set()

        for mrna in mrnas:
            codons = [
                mrna[i:i + 3]
                for i in range(0, len(mrna) - 2, 3)
            ]

            protein = []

            for codon in codons:
                amino_acid = genetic_code[codon]

                if amino_acid is None:
                    break

                protein.append(amino_acid)

            output = ''.join(protein)

            if start_codon:
                start = output.find('M')

                if start == -1:
                    continue

                output = output[start:]

            proteins.add(output)

        if stdout:
            log._stdout(proteins)

        return proteins