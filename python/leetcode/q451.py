from collections import Counter

class Solution:
    def frequencySort(self, s: str) -> str:
        # 1. Count character frequencies: O(n)
        counts = Counter(s)
        
        # 2. Create buckets where index = frequency: O(n)
        max_freq = max(counts.values())
        buckets = [[] for _ in range(max_freq + 1)]
        
        for char, freq in counts.items():
            buckets[freq].append(char)
