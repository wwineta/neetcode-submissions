class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_to_count = defaultdict(int)
        for num in nums:
            num_to_count[num] += 1
        freqs = list(num_to_count.values())
        freqs.sort()
        asked = freqs[-k]
        return [n for n,count in num_to_count.items() if count >= asked]