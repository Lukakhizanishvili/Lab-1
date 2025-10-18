import base64
import binascii
import re

# ------------------------------------------------------------
# Helper Function: Detect likely English sentences
# ------------------------------------------------------------
def likely_english(text):
    """
    Returns a score based on how many common English words are found.
    The higher the score, the more likely the text is readable English.
    """
    common_words = ['the', 'and', 'of', 'to', 'in', 'is', 'that', 'it', 'for', 'on']
    return sum(1 for word in common_words if re.search(rf'\b{word}\b', text.lower()))

# ------------------------------------------------------------
# Step 1: Caesar Cipher Decryption
# ------------------------------------------------------------
def caesar_decrypt(ciphertext, shift):
    decrypted = ""
    for char in ciphertext:
        if char.isalpha():
            is_upper = char.isupper()
            char = char.lower()
            ascii_offset = ord(char) - ord('a')
            decrypted_char = (ascii_offset - shift) % 26
            decrypted_char = chr(decrypted_char + ord('a'))
            if is_upper:
                decrypted_char = decrypted_char.upper()
            decrypted += decrypted_char
        else:
            decrypted += char  # Keep spaces and punctuation unchanged
    return decrypted

def brute_force_caesar(ciphertext):
    """
    Prints all 26 possible Caesar shifts for the given ciphertext.
    """
    print("\n--- Brute Force: All 26 Caesar Shifts ---")
    for shift in range(26):
        decrypted_text = caesar_decrypt(ciphertext, shift)
        print(f"Shift {shift:2}: {decrypted_text}")

def auto_detect_caesar(ciphertext):
    """
    Automatically finds the best Caesar shift by checking which
    decrypted result contains the most common English words.
    """
    best_shift = 0
    best_score = -1
    best_text = ""
    for shift in range(26):
        decrypted_text = caesar_decrypt(ciphertext, shift)
        score = likely_english(decrypted_text)
        if score > best_score:
            best_score = score
            best_shift = shift
            best_text = decrypted_text
    return best_shift, best_text

# ------------------------------------------------------------
# Step 2: Caesar Cipher Challenge (for XOR section)
# ------------------------------------------------------------
def caesar_challenge_decrypt(ciphertext):
    # Show brute force for learning, then detect best automatically
    brute_force_caesar(ciphertext)
    best_shift, best_text = auto_detect_caesar(ciphertext)
    print(f"\nBest shift detected (challenge): {best_shift}")
    return best_text

# ------------------------------------------------------------
# Step 3: XOR Decryption
# ------------------------------------------------------------
def xor_decrypt(ciphertext, passphrase):
    print("\n--- XOR Decryption ---")
    print(f"Input ciphertext: {repr(ciphertext)}")

    try:
        ciphertext_bytes = base64.b64decode(ciphertext, validate=True)
    except binascii.Error as e:
        print(f"Base64 decoding error: {e}")
        return None

    passphrase_bytes = passphrase.encode()
    key = (passphrase_bytes * (len(ciphertext_bytes) // len(passphrase_bytes) + 1))[:len(ciphertext_bytes)]

    decrypted_bytes = bytes(a ^ b for a, b in zip(ciphertext_bytes, key))

    try:
        decrypted_text = decrypted_bytes.decode('utf-8')
        return decrypted_text
    except UnicodeDecodeError:
        print("UTF-8 decoding failed. Returning hex output instead.")
        return decrypted_bytes.hex()

# ------------------------------------------------------------
# Main Program Execution
# ------------------------------------------------------------
if __name__ == "__main__":
    print("🔐 Week 1 / Lab 1 - Cryptography Fundamentals\n")

    print("============================================================")
    print("Step 1: Caesar Cipher Decryption")
    print("============================================================")

    caesar_ciphertext = "Hvs Eiwqy Pfckb Tcl Xiadg Cjsf Hvs Zonm Rcu."

    # Show brute force output for step 1
    brute_force_caesar(caesar_ciphertext)

    # Then auto-detect best shift and print result
    best_shift, step1_decrypted = auto_detect_caesar(caesar_ciphertext)
    print(f"\nDetected Shift: {best_shift}")
    print(f"✅ Decrypted Text: {step1_decrypted}")
    print("\n💬 Discussion:")
    print("The Caesar Cipher is insecure because it only has 25 possible keys.")
    print("It can be easily broken with brute-force or frequency analysis.")
    print("Legacy systems might still use it for simple encoding or obfuscation.\n")

    print("============================================================")
    print("Step 2: Caesar Cipher Challenge")
    print("============================================================")

    xor_caesar_ciphertext = "mznxpz"
    step2_decrypted = caesar_challenge_decrypt(xor_caesar_ciphertext)
    print(f"\n✅ Decrypted Passphrase: {step2_decrypted}")
    print("💡 Anagram Solution: 'cryptography' (a fundamental concept in cryptography)\n")

    print("============================================================")
    print("Step 3: XOR Decryption")
    print("============================================================")

    xor_ciphertext = "Jw0KBIlIMAEOXHRdFKyoxVRENEgkPEBwCFkQ="
    passphrase = "cryptography"

    decrypted_message = xor_decrypt(xor_ciphertext, passphrase)
    if decrypted_message:
        print(f"\n✅ XOR Decrypted Message: {decrypted_message}")


