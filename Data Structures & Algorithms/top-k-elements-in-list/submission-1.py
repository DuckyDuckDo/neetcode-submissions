class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter_hashmap = {}
        for num in nums:
            counter_hashmap[num] = counter_hashmap.get(num, 0) + 1
        
        pairs = [(freq, num) for num, freq in counter_hashmap.items()]
        heapq.heapify(pairs)


        while len(pairs) > k:
            heapq.heappop(pairs)
        
        return [x[1] for x in pairs]