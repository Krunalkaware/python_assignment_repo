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

print("Concatenation:", sentence + " - Python")

print("Repetition:", "Hi " * 3)

word = input("Enter a word to search: ")
print("Word is present:", word in sentence)
