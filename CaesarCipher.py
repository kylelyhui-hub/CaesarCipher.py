def encrypt(text, rotation_amount):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + rotation_amount) % 26 + base)
        else:
            result += char
    return result
 # replace this function by the one you wrote earlier in this tutorial

def count_letter_frequencies(text):
    text = text.upper()
    alphabet = [chr(65 + x) for x in range(26)]
    result = {letter: 0 for letter in alphabet}

    for char in text:
        if char in result:
            result[char] += 1

    return result
 # replace this function by the one you wrote earlier in this tutorial

def calc_max_frequency_letter(letter_frequencies):
    max_letter = None
    max_count = -1
    for letter, count in letter_frequencies.items():
        if count > max_count:
            max_count = count
            max_letter = letter
    return max_letter
 # replace this function by the one you wrote earlier in this tutorial
    
def calculate_caesar_rotation_amount(most_common_letter):
    rotation = ord(most_common_letter) - ord('E')
    if rotation > 25:
        rotation -= 26
    if rotation < -25:
        rotation += 26
    return rotation
 # replace this function by the one you wrote earlier in this tutorial
    
def break_caesar_code(coded_text):
     # TODO finish this function
     # It can be written very easily by making calls to the above 4 functions appropriately, and reversing the caeser-amount
    freqs = count_letter_frequencies(coded_text)
    most_common = calc_max_frequency_letter(freqs)
    rotation = calculate_caesar_rotation_amount(most_common)
    return encrypt(coded_text, -rotation)
