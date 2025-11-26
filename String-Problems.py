# 1. Input a string and count vowels, consonants, digits, and spaces.
s = input("Enter a string: ")
vowels = 0
consonants = 0
digits = 0
spaces = 0
for ch in s:
    if ch.lower() in "aeiou":
        vowels += 1
    elif ch.isalpha():
        consonants += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
print("Vowels:", vowels)
print("Consonants:", consonants)
print("Digits:", digits)
print("Spaces:", spaces)

# 2. Check if a given string is a palindrome.
text = input("Enter a string to check palindrome: ")
if text == text[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")

# 3. Replace all spaces in a sentence with '-'.
sentence = input("Enter a sentence: ")
print("Modified sentence:", sentence.replace(" ", "-"))

# 4. Print characters at even index positions.
word = input("Enter a word: ")
print("Characters at even index positions:")
for i in range(0, len(word), 2):
    print(f"Index {i}: {word[i]}")

# 5. Input a sentence and print each word on a new line.
sentence2 = input("Enter a sentence: ")
print("Words in sentence:")
for w in sentence2.split():
    print(w)

# 6. Count occurrences of a specific character in a string.
st = input("Enter a string: ")
ch = input("Enter a character to count: ")
print(f"Occurrences of '{ch}':", st.count(ch))

# 7. Find the longest word in a sentence.
sent3 = input("Enter a sentence: ")
words = sent3.split()
longest = max(words, key=len)
print("Longest word:", longest)

# 8. Remove duplicate characters from a string.
dup = input("Enter a string: ")
result = ""
for c in dup:
    if c not in result:
        result += c
print("String without duplicates:", result)
