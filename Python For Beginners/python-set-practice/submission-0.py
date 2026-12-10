from typing import List

def contains_duplicate(words: List[str]) -> bool:
    for i in range(0, len(words)):
        for j in range(i + 1, len(words)):
            if words[i] == words[j]:
                return True
    return False



print(contains_duplicate(["hello", "world", "hello"])) 
print(contains_duplicate(["hello", "world", "i", "am", "great"])) 
print(contains_duplicate(["hello", "hello", "hello"])) 
print(contains_duplicate(["Hello", "hellooo", "hello"])) 
