from collections import Counter

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        # 1. Count the frequency of each number: {num: count}
        count = Counter(nums)
        
        # 2. Create buckets where index = frequency, value = list of numbers with that frequency
        # Max possible frequency is len(nums)
        freq = [[] for _ in range(len(nums) + 1)]
        for num, c in count.items():
            freq[c].append(num)
            
        # 3. Iterate backwards from highest frequency to collect the top k elements
        res = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res
