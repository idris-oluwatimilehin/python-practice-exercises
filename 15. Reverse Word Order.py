# Exercise: Reverse Word Order (Practice Python)
#
# Write a function that takes a sentence and returns it with the words
# in reverse order.
# Example: "My name is Michele" -> "Michele is name My"


def reverse_words(sentence):
    words = sentence.split()
    return " ".join(words[::-1])


sentence = input("Type a sentence with several words: ")
print(reverse_words(sentence))
