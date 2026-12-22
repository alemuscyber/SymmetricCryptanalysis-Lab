from Crypto.Cipher import AES 
iv = bytes.fromhex("aabbccddeeff00998877665544332211") 
ciphertext 
= 
bytes.fromhex("764aa26b55a4da654df6b19e4bce00f4ed05e09346fb0e762583cb7da2ac93a2") 
target_text = b"This is a top secret." 
f = open('words.txt', 'r') 
 
 
# Word Looping 
for line in f: 
    # Rm hidden newline character at the end of the word 
    word = line.strip('\n') 
     
    # skip if length of word > 16 
    if len(word) > 16: 
        continue 
         
    # Calculate digit count and add them 
    pad_count = 16 - len(word) 
    padded_word = word + ('#' * pad_count) 
     
    # Convert string into bytes for AES ingestion 
    key_bytes = bytes(padded_word, 'utf-8') 
     
    # Decrypt 
    cipher = AES.new(key_bytes, AES.MODE_CBC, iv) 
    decrypted_output = cipher.decrypt(ciphertext) 
     
    # Check for target coincidence  
    if target_text in decrypted_output: 
        print("Success! The key was found.") 
        print("Word:", word) 
        print("Full Key:", padded_word) 
        break 
 
f.close()