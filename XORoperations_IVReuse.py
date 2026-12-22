# XOR two bytearrays 
def xor(first, second): 
return bytearray(x^y for x,y in zip(first, second)) 
MSG   = "This is a known message!" 
HEX_1 = "a469b1c502c1cab966965e50425438e1bb1b5f9037a4c159" 
HEX_2 = "bf73bcd3509299d566c35b5d450337e1bb175f903fafc159" 
# Convert ascii string to bytearray 
D1 = bytes(MSG, 'utf-8') 
# Convert hex string to bytearray 
D2 = bytearray.fromhex(HEX_1) 
D3 = bytearray.fromhex(HEX_2) 
# r1 XORs C1 and C2 
r1 = xor(D2, D3) 
# r2 XORs the result of (C1 XOR C2) with P1 to get P2 
r2 = xor(r1, D1) 
# Print secret 
print("The secret message is:", r2.decode('utf-8', errors='ignore')) 