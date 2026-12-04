barcodes = []

with open("barcodes.txt") as bc:
    for row in bc:
        if row.strip():
            barcodes.append(row.strip())


def find_sequence(barcode):
    for length in range(1, len(barcode) + 1):
        seq = ["?"] * length

        for i, char in enumerate(barcode):
            if char == "?":
                continue

            pos = i % length

            if seq[pos] == "?":
                seq[pos] = char
            elif seq[pos] != char:
                break
        else:
            return "".join(seq)


def merge_sequences(seq1, seq2):
    if len(seq1) != len(seq2):
        return None

    merged = []

    for a, b in zip(seq1, seq2):
        if a == "?":
            merged.append(b)
        elif b == "?" or a == b:
            merged.append(a)
        else:
            return None

    return "".join(merged)


def minimize_sequences(sequences):
    # Poistetaan identtiset sekvenssit.
    sequences = list(set(sequences))

    # Käsitellään ensin sekvenssit, joissa on vähiten jokereita.
    sequences.sort(key=lambda s: (s.count("?"), s))

    groups = []

    for seq in sequences:
        best_index = None
        best_merge = None

        for i, group in enumerate(groups):
            merged = merge_sequences(seq, group)

            if merged is not None:
                if best_merge is None or (
                    merged.count("?") > best_merge.count("?")
                ):
                    best_index = i
                    best_merge = merged

        if best_index is not None:
            groups[best_index] = best_merge
        else:
            groups.append(seq)

    return sorted(set(seq.replace("?", "r") for seq in groups))

sequences = []

for barcode in barcodes:
    seq = find_sequence(barcode)
    seq = seq.replace("?", "r")
    sequences.append(seq)

print("Sekvenssit:", sequences)
print("Ohjeiden määrä:", sum(map(len, sequences)))
