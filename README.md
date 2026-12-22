# Applied Symmetric Cryptography & Implementation Auditing
Modern symmetric encryption algorithms like AES-128 are mathematically sound you cannot brute-force them with today's hardware. Yet encrypted systems get breached with high frequency. **Why?** --> **Implementation mistakes.**

In this lab, I audited symmetric encryption setups using OpenSSL and Python to demonstrate how real-world misconfigurations (like choosing the wrong cipher mode, reusing an Initialization Vector-IV, or using weak key-generation habits) completely bypass the math and expose sensitive data.

**Tools Used:**
- `Python 3`
- `PyCryptodome`
- `OpenSSL`
- `Linux CLI`
- `Netcat`

---

## 1. Visual Proof: Why Encryption Mode Matters (ECB vs. CBC)

Simply "turning on AES" isn't enough. I encrypted a bitmap image using two different block cipher modes and compared the results:

- Electronic Codebook (ECB)
- Cipher Block Chaining (CBC)

**The Flaw:** ECB encrypts identical blocks of data into identical blocks of ciphertext. Large areas of the same color produce repeating patterns, allowing the original shapes to bleed straight through the encryption.

**The Fix:** CBC chains each block to the previous one using an XOR operation, turning the output into indistinguishable static noise.

![Image Alt](https://github.com/alemuscyber/SymmetricCryptanalysis-Lab/blob/main/Images/ECBvsCBC.png)

## 2. How Padding & Corrupted Data Behave Under the Hood

To understand how block ciphers handle real-world data and network errors, I ran two controlled experiments in OpenSSL:

**Experiment 1: Inspecting PKCS#7 Padding**

PKCS#7 is a mechanism that is normally hidden from the user during standard decryption.

![Image Alt](https://github.com/alemuscyber/SymmetricCryptanalysis-Lab/blob/main/Images/Padding.png)

By encrypting 5-, 10-, and 16-byte files in AES-128-CBC and decrypting them with `nopad` revealed how AES pads incomplete 16-byte blocks (appending hex `0b` for 11 missing bytes, `06` for 6, and a full extra block of `10` for an exact 16-byte file). By contrast, stream-oriented Cipher Feedback (CFB) mode required zero padding.

**Experiment 2: Error Propagation Testing**

I wrote a simple Python script to flip a single bit (byte 55) in four encrypted files and measured the blast radius:

![Image Alt](https://github.com/alemuscyber/SymmetricCryptanalysis-Lab/blob/main/Images/SingleBitFlip.png)

![Image Alt](https://github.com/alemuscyber/SymmetricCryptanalysis-Lab/blob/main/Images/ECB%26CBC_ErrorPropagation.png)

![Image Alt](https://github.com/alemuscyber/SymmetricCryptanalysis-Lab/blob/main/Images/CFB%26OFB_ErrorPropagation.png)

**ECB** mode scrambled only the single 16-byte block containing the error. **CBC** mode scrambled the corrupted block and flipped one corresponding bit in the next block. **CFB** mode corrupted the data until the bad bit shifted out of the feedback register. **Output Feedback (OFB)** mode altered only that exact single character, leaving the rest of the file intact.

## 3. Breaking Encryption through Initialization Vector (IV) Misuse

An IV ensures that encrypting the same message twice produces different ciphertexts. When developers reuse or predict IVs, the entire system is subject to collapse.

**A. Recovering a Secret Without the Key (OFB IV Reuse)**

When two messages are encrypted with the same key and IV in OFB mode, they share the exact same keystream. By XORing the two ciphertexts together with a known plaintext, the keystream cancels out completely. Using a short Python script, I recovered the hidden message (`Order: Launch a missile!`) without ever knowing the encryption key.

![Image Alt](https://github.com/alemuscyber/SymmetricCryptanalysis-Lab/blob/main/Images/Reusing_IV.png)

**B. Chosen-Plaintext Attack Against a Live Oracle (Predictable IV)**

I connected to a live encryption oracle over 'netcat' that leaked the next IV it planned to use. Because CBC XORs plaintext with the IV before encrypting, I crafted a hex payload that mathematically canceled out the upcoming IV and injected the target's original IV instead. As a result, the server returned a matching ciphertext, confirming the hidden message was `Yes`.

![Image Alt](https://github.com/alemuscyber/SymmetricCryptanalysis-Lab/blob/main/Images/Predictable_IV.png)

## 4. Cracking a Weak AES-128 Key with Python

Even with a secure mode (CBC) and a proper IV, low-entropy keys break the system. In this scenario, the 128-bit AES key was generated from an English word padded with `#` characters to reach 16 bytes.

I wrote a Python dictionary attack script using `PyCryptodome` to iterate through a wordlist, pad each candidate, and test decryption against a known plaintext snippet. It successfully recovered the key `Syracuse########` in seconds.

![Image Alt](https://github.com/alemuscyber/SymmetricCryptanalysis-Lab/blob/main/Images/AES128_Crack.png)

## Lab Key Takeaways:
- **Avoid ECB mode** for anything larger than a single block; default to authenticated modes like AES-GCM or pair CBC with an HMAC.
- **IVs must be randomized and never reused** under the same key.
- **Strong algorithms cannot save weak keys:** always use a Key Derivation Function (KDF) or a Cryptographically Secure Pseudo-Random Number Generator (CSPRNG) that pulls from a secure entropy pool such as python's `os.urandom()` rather than padded human passwords.

---

## Acknowledgments & Lab Environment

This project was conducted using the open-source [SEED Labs: Secret-Key Encryption Lab](https://seedsecuritylabs.org/Labs_20.04/Crypto/Crypto_Encryption/) environment developed by Dr. Wenliang Du at Syracuse University. All analysis, scripts, and documentation are my own work.
