files = ['ecb.bin', 'cbc.bin', 'cfb.bin', 'ofb.bin']
for f in files:
with open(f, 'rb+') as file:
file.seek(54)
byte = file.read(1)
file.seek(54)
file.write(bytes([byte[0] ^ 1]))