def count_words(sentence):
    num_chars = len(sentence)
    num_words = len(sentence.split())

    vowels = "aeiouAEIOU"
    num_vowels = 0


    for ch in sentence:
        if ch in vowels:
            num_vowels += 1

    return num_chars, num_words, num_vowels

sentence = input("Enter your sentence: ")

chars, words, vowels = count_words(sentence)


print("Number of characters :", chars)
print("Number of words      :", words)
print("Number of vowels     :", vowels)