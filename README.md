# Applied Symmetric Cryptography & Implementation Auditing
Modern symmetric encryption algorithms like AES-128 are mathematically sound you cannot brute-force them with today's hardware. Yet encrypted systems get breached with high frequency. **Why?** --> **Implementation mistakes.**

In this lab, I audited symmetric encryption setups using OpenSSL and Python to demonstrate how real-world misconfigurations (like choosing the wrong cipher mode, reusing an Initialization Vector-IV, or using weak key-generation habits) completely bypass the math and expose sensitive data.

**Tools Used:**
- Python 3
- PyCryptodome
- OpenSSL
- Linux CLI
- Netcat

---

## 1. Visual Proof: Why Encryption Mode Matters (ECB vs. CBC)
Simply "turning on AES" isn't enough. I encrypted a bitmap image using two different block cipher modes and compared the results:

- Electronic Codebook (ECB)
- Cipher Block Chaining (CBC)

**The Flaw:** ECB encrypts identical blocks of data into identical blocks of ciphertext. Large areas of the same color produce repeating patterns, allowing the original shapes to bleed straight through the encryption.

**The Fix:** CBC chains each block to the previous one using an XOR operation, turning the output into indistinguishable static noise.
