def print_string_characters(word1: str, word2: str) -> None:
    n1 = len(word1)
    n2 = len(word2)

    for i in range(n1):
        print(word1[i])
    
    for j in range(n2):
        print(word2[j])




# do not modify below this line
print_string_characters("Hello, World!", "Good Job!")
