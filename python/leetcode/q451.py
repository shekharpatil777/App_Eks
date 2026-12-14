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
            
        # 3. Build result string from highest frequency to lowest: O(n)
        result = []
        for freq in range(max_freq, 0, -1):
            for char in buckets[freq]:
                result.append(char * freq)
                
        return "".join(result)