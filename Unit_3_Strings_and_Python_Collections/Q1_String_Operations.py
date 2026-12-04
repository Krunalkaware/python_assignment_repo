# Unit 3 - Q1: String Operations and String Methods

sentence = input("Enter a sentence: ")

print("Length:", len(sentence))
print("Uppercase:", sentence.upper())
print("Lowercase:", sentence.lower())
print("Without leading/trailing spaces:", sentence.strip())

old_word = input("Enter the word to replace: ")
new_word = input("Enter the new word: ")
print("After replacement:", sentence.replace(old_word, new_word))

character = input("Enter a character to count: ")
print("Character occurrences:", sentence.count(character))

start_text = input("Enter text to check at the start: ")
end_text = input("Enter text to check at the end: ")
print("Starts with:", sentence.startswith(start_text))
print("Ends with:", sentence.endswith(end_text))

# Concatenation joins strings.
print("Concatenation:", sentence + " - Python")

# Repetition repeats a string.
print("Repetition:", "Hi " * 3)

# Membership checks whether text is present.
word = input("Enter a word to search: ")
print("Word is present:", word in sentence)
