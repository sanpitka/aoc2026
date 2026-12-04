import re

barcodes = []
with open("barcodes.txt") as bc:
    for row in bc:
        barcodes.append(row.strip())

def is_sequence(ref, string):
    reflength = len(ref)
    substrs = []
    for i in range(0, len(string), reflength):
        substrs.append(string[i : i + reflength])
    first_sub = substrs[0]
    
    for i in range(reflength):
        expected = None if ref[i] == "?" else ref[i]
        for sub in substrs:
            if i >= len(sub):
                continue

            char = sub[i]
            if char == "?":
                continue

            if expected is None:
                expected = char
            elif char != expected:
                return False

    return True         

    
def find_sequences(barcode):
    seq_length = 1
    seq = barcode[0]
    for i in range(1, len(barcode)):
        if not is_sequence(seq, barcode):
            seq += barcode[i]
            seq_length += 1
    return(seq_length)

instructions = 0
for code in barcodes:
    instructions += find_sequences(code)
print(instructions)

            

