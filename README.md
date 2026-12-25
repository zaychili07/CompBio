# Computational Biology: Learning Log

I'm an undergraduate in **applied mathematics and data science** teaching myself computational biology.
I learned Java first and R second, and I'm using bioinformatics problems to get fluent in **Python**.
This repo holds my solutions, each written and commented by me as I worked through it.

## Rosalind

[Rosalind](https://rosalind.info) is a set of bioinformatics problems built from real molecular-biology tasks.
Every answer is checked against a fresh dataset.

### Bioinformatics Stronghold

| Problem | File | What it does | Key ideas |
|---|---|---|---|
| Counting DNA Nucleotides | [`DNA_nucleotides.py`](rosalind/dna_stronghold/DNA_nucleotides.py) | Counts A, C, G, T in a DNA string | dictionaries as counters |
| Transcribing DNA into RNA | [`transcribing_dna.py`](rosalind/dna_stronghold/transcribing_dna.py) | Converts DNA to RNA (T → U) | building strings in a loop |
| Complementing a Strand of DNA | [`dna_complements.py`](rosalind/dna_stronghold/dna_complements.py) | Reverse complement of a DNA strand | slicing with a step (`[::-1]`), lookup tables |
| Rabbits and Recurrence Relations | [`wascally_wabbits.py`](rosalind/dna_stronghold/wascally_wabbits.py) | Population growth with k offspring per pair | recurrence F(n) = F(n−1) + k·F(n−2), solved with a loop instead of recursion |
| Mortal Fibonacci Rabbits | [`mortal_fib_rabbits.py`](rosalind/dna_stronghold/mortal_fib_rabbits.py) | Population growth when rabbits die after m months | age-structured population model kept in a list |
| Computing GC Content | [`computing_GC.py`](rosalind/dna_stronghold/computing_GC.py) | Finds the FASTA record with the highest GC % | parsing FASTA files, tracking a running maximum |
| Finding a Motif in DNA | [`finding_motif_in_dna.py`](rosalind/dna_stronghold/finding_motif_in_dna.py) | Every position where a motif occurs, overlaps included | sliding window, `range` stop at `len(s) - len(t) + 1`, 0- vs 1-based positions |
| Consensus and Profile | [`consensus_and_profile.py`](rosalind/dna_stronghold/consensus_and_profile.py) | Profile matrix and consensus string for aligned DNA | FASTA parsing, dictionary of lists `count[letter][i]`, nested loops, running maximum |
| Introduction to Random Strings | [`intro_to_random_strings.py`](rosalind/dna_stronghold/intro_to_random_strings.py) | Log10 probability that a random string with a given GC-content matches the DNA | `float`, `math.log10`, logs turn a product into a sum, nested loops |
| Speeding Up Motif Finding | [`speeding_up_motifs.py`](rosalind/dna_stronghold/speeding_up_motifs.py) | Failure array of the Knuth–Morris–Pratt algorithm | reusing saved answers instead of restarting, `while` fallback, writing output to a file. **Worked through with help; on my list to re-derive from memory** |
| Overlap Graphs | [`overlap_graphs.py`](rosalind/dna_stronghold/overlap_graphs.py) | Connect strings whose last 3 letters match another's first 3 | FASTA into a dictionary (name -> dna), nested loops over every pair, `[-k:]` vs `[:k]`, keys vs values |
| Genome Assembly as Shortest Superstring | [`shortest_superstring.py`](rosalind/dna_stronghold/shortest_superstring.py) | Glue overlapping DNA pieces back into one string | solved the sample on paper first, `pop(0)`, `while list:`, gluing on both the right and the left, `piece[L:]` vs `piece[:-L]`, `break` to restart the search |
| Calculating Expected Offspring | [`expected_offspring.py`](rosalind/dna_stronghold/expected_offspring.py) | Expected number of dominant-trait children from 6 couple types | expected value = count × children × probability, `int()` on a list (`[int(x) for x in s]`), lining up two lists with `[i]` |
| Finding a Shared Motif | [`finding_shared_motif.py`](rosalind/dna_stronghold/finding_shared_motif.py) | Longest piece of DNA shared by every string | pieces from the shortest string, longest first; `min(..., key=len)`, `all(...)`, a flag to `break` out of two loops |
| Longest Increasing Subsequence | [`longest_increasing_subsequence.py`](rosalind/dna_stronghold/longest_increasing_subsequence.py) | Longest run going up and longest going down in a shuffled list | **dynamic programming** (a table where each answer reuses earlier ones), a `came_from` list to rebuild the answer, `max` + `.index`, `while` to follow arrows back, `.reverse()` |
| Reversal Distance | [`reversal_distance.py`](rosalind/dna_stronghold/reversal_distance.py) | Fewest chunk-flips to turn one list into another | **breadth-first search** (layer by layer), searching from both ends to meet in the middle, my first function (`def`/`return`), sets and `&`, tuples, `[::-1]`, splitting on blank lines (`"\n\n"`) |
| Sorting by Reversals | [`sorting_by_reversals.py`](rosalind/dna_stronghold/sorting_by_reversals.py) | Fewest flips to turn one list into another, and which flips | REAR's search plus **parent pointers**: a dictionary storing where each list came from (`seen[q] = (p, i, j)`), `None` for "no parent", `.keys() &`, walking the pointers back to rebuild the path. Did most of it on my own |
| Independent Alleles | [`independent_alleles.py`](rosalind/dna_stronghold/independent_alleles.py) | Chance that at least N of 2^k descendants are AaBb | worked the genetics on paper (crossing with Aa is always 50% Aa, so P(AaBb) = 1/4 every generation); the **binomial formula** with `math.comb`, `**` for powers; chaining `[int(x) for x in f.read().split()]`. Code walked through with help |
| Finding a Protein Motif | [`finding_a_protien_motif.py`](rosalind/dna_stronghold/finding_a_protien_motif.py) | Downloads each protein from UniProt and finds every N-glycosylation motif `N{P}[ST]{P}` | read `[ ]` (one of these) and `{ }` (anything but) on paper first; SUBS's sliding window with 4 per-letter checks (`==`, `!=`, `in "ST"`, `and`); my first download from a real database with `urllib.request.urlopen(...).read().decode()`; `split("_")[0]`, `"".join` |
| Counting Point Mutations | [`counting_point_mutations.py`](rosalind/dna_stronghold/counting_point_mutations.py) | Hamming distance between two DNA strings | `zip` to walk two strings side by side |
| Mendel's First Law | [`mendelian_inheritance.py`](rosalind/dna_stronghold/mendelian_inheritance.py) | Probability that offspring show the dominant trait | probability without replacement, worked on paper first |
| Translating RNA into Protein | [`rna_to_protien.py`](rosalind/dna_stronghold/rna_to_protien.py) | Translates RNA codon by codon until a stop codon | sliding window `s[i:i+3]`, dictionary lookup, `break` |
| Inferring mRNA from Protein | [`inferring_rna_from_protein.py`](rosalind/dna_stronghold/inferring_rna_from_protein.py) | Counts the RNA strings that could encode a protein | counting with `dict.get(k, 0) + 1`, running product mod 1,000,000 |
| Enumerating Gene Orders | [`ennumerating_gene_orders.py`](rosalind/dna_stronghold/ennumerating_gene_orders.py) | Lists every permutation of 1..n | `itertools.permutations`, `print(*p)` |
| Partial Permutations | [`partial_permutations.py`](rosalind/dna_stronghold/partial_permutations.py) | Counts ordered picks of k from n | counting down with `range(n, n-k, -1)`, modular arithmetic |
| Enumerating k-mers Lexicographically | [`enumerating_kmers.py`](rosalind/dna_stronghold/enumerating_kmers.py) | Every length-n string from an ordered alphabet | `itertools.product(repeat=n)`, `"".join` |
| Ordering Strings of Varying Length | [`organizing_strings_of_different_length.py`](rosalind/dna_stronghold/organizing_strings_of_different_length.py) | Every string up to length n in alphabet order | nested loops, `.append`, `sorted(key=...)` |

### Python Village (warm-up)

| Problem | File | Key ideas |
|---|---|---|
| Variables and Some Arithmetic | [`ex1.py`](rosalind/python_villiage/ex1.py) | `**` for powers (not `^`, which is XOR in Python) |
| Strings and Lists | [`strings.py`](rosalind/python_villiage/strings.py) | slicing, zero-based and end-exclusive indexing |
| Conditions and Loops | [`conditions_and_logic.py`](rosalind/python_villiage/conditions_and_logic.py) | `range`, `%`, running totals |
| Working with Files | [`every_other_word.py`](rosalind/python_villiage/every_other_word.py) | reading files, step slicing `[1::2]` |
| Dictionaries | [`dictionaries.py`](rosalind/python_villiage/dictionaries.py) | counting words with a dictionary |

## What I've learned so far

- **Break the problem into steps before coding.** When a solution goes wrong, it's usually because one step was still too big.
  Now I write the steps as numbered comments first, then fill in the code.
- **Coming from Java and R:** Python uses indentation instead of braces, `^` is not exponentiation,
  ranges and slices stop one before the end, and a dictionary is Python's `HashMap`.
- **The math matters:** the rabbit problems are linear recurrences. For k = 2, the closed form
  F(n) = (2ⁿ − (−1)ⁿ)/3 checks the loop's answer exactly.
- **Count, don't list:** MRNA and PPER only need *how many*, not the strings themselves, so a running product
  with `% 1_000_000` replaces generating millions of possibilities.
- **Read the notation before coding:** in MPRT I read `[ST]` as "S then T", but it's *one* letter that is S or T.
  Working the sample on paper box by box showed exactly why my code found 2 but missed 3.
- **Rename everywhere:** renaming a variable in one spot but not another gave me a `KeyError`.
  Now I use the editor's Rename Symbol (F2).

## My debugging checklist

The slips I make most often. When something breaks, I check these first:

| Slip | Quick check |
|---|---|
| `total = ...` instead of `total = total + ...` | Is it a running total? Then `total` goes on both sides. |
| `{}` or `""` when I meant a list | Collecting many things? Use `[]`. (`[]` list, `{}` dictionary, `""` string) |
| Naming a variable `range` | Never use a Python built-in as a variable name. |
| `else` or `.append` at the wrong indent | Does it line up exactly with what it belongs to? (4 spaces per level) |
| Using a leftover variable (`seq`, `i`, `n`) | Is this the variable from *this* loop? |
| Off-by-one in `range` or positions | `range` stops one before the end; Python counts from 0, Rosalind from 1. |
| Mixing up dictionary keys and values | Keys are the names (`a`), values are the data (`seqs[a]`). Which one am I comparing? |
| Code in the wrong block (inside vs outside a loop) | Should this run every pass, or once at the end? Line it up with that. |
| Wrong output format | Exact order (A, C, G, T), spaces via `print(*list)`, and paste *all* of the output. |

## Patterns I know by heart

Beginnings and building blocks that keep coming back. When a step of my plan sounds like one of these, I already know the code.

**Read a FASTA file** (CONS, KMP, GRPH, LONG)
```python
with open("rosalind_xxx.txt") as f:
    s = f.read().split(">")[1:]          # one piece per record, skip the empty first piece

for record in s:
    lines = record.strip().split("\n")   # that record's lines
    name = lines[0]                      # first line = the name
    dna = "".join(lines[1:])             # the DNA, glued into one string
```

**Running total** (PPER, PROB, MRNA)
```python
total = 1                      # or 0 for a sum
for x in things:
    total = total * x          # total on BOTH sides
```

**Count down with `range`** (PPER, LONG)
```python
for i in range(10, 5, -1):     # 10, 9, 8, 7, 6 (stop is never reached)
```

**Every pair, a loop inside a loop** (GRPH, LONG)
```python
for a in seqs:
    for b in seqs:
        if a != b and ...:     # skip pairing something with itself
```

**Ends and starts of a string** (GRPH, LONG)
```python
dna[-k:]    # last k letters
dna[:k]     # first k letters
dna[k:]     # everything after the first k
dna[:-k]    # everything except the last k
```

**Read numbers from a one-line file, chained** (LIA)
```python
k, N = [int(x) for x in f.read().split()]   # "5 7" -> [5, 7] -> k=5, N=7  (read inside out)
```

**Print a list without brackets** (SUBS, PROB, KMP)
```python
print(*results)                  # 1 2 3, not [1, 2, 3]
print(*results, file=out)        # same, but into a file
```

## Running the code

Each script reads the Rosalind dataset from the same folder:

```bash
cd rosalind/dna_stronghold
python DNA_nucleotides.py      # expects rosalind_dna.txt next to it
```

Datasets aren't included (they're generated per user by Rosalind).

## Up next

- More Bioinformatics Stronghold problems (open reading frames and onward)
- HarvardX *Data Analysis for the Life Sciences* (statistics for genomics, in R)
- DeepChem tutorials: deep learning on molecules
