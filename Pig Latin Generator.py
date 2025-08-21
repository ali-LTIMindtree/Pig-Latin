def pig_latin(word):
    vowels = "aeiouAEIOU"
    if word[0] in vowels:
        return word + "way"
    else:
        for i, letter in enumerate(word):
            if letter in vowels:
                return word[i:] + word[:i] + "ay"
        return word + "ay"  # No vowels found

def text_to_pig_latin(text):
    words = text.split()
    return ' '.join(pig_latin(word) for word in words)

if __name__ == "__main__":
    user_input = input("Enter text: ")
    print("Pig Latin:", text_to_pig_latin(user_input))