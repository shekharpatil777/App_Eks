from typing import List

class Solution:
    def findAllConcatenatedWordsInADict(self, words: List[str]) -> List[str]:
        word_set = set(words)
        memo = {}

        def can_form(word: str) -> bool:
            if word in memo:
                return memo[word]

            # Try splitting the word into prefix and suffix at every possible index
            for i in range(1, len(word)):
                prefix = word[:i]
                suffix = word[i:]

                if prefix in word_set:
                    # Valid if suffix is directly in the set OR can be formed recursively

