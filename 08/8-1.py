seed = "rbpvndfg"
start = 1000000000000001626
length = 16

string = bytearray(seed, "ascii")
i = 0

while len(string) < start + length:
    reversed_end = string[i:i+i+1][::-1]
    string += reversed_end
    i += 1
    
print(string[start-1:start+length-1])
