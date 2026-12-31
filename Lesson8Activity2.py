input("First Set Bit - the rightmost 1 in the binary number, Press Enter")
print(" 5 -> binary:", bin(5)[2:], "First 1 at position 0")
print("8 -> binary:", bin(8)[2:], "First 1 at position 3")

n = int(input("Enter a number to find the position of the first set bit: "))
input("Watch bits drop until the first 1 appears! Press Enter")
temp = n
position = 0
while temp > 0:
    if temp > 0:
        print( "binary:", bin(temp)[2:], "Last bit:", temp & 1)
        if temp & 1:
            break
        position += 1
        temp >>= 1
    print("The position of the first set bit in", n, "is:", position)