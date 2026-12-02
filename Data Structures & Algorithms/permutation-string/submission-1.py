class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        target_hashmap = {}
        for char in s1:
            target_hashmap[char] = target_hashmap.get(char, 0) + 1

        curr_hashmap = {}
        l = 0
        for r in range(len(s2)):
            curr_hashmap[s2[r]] = curr_hashmap.get(s2[r], 0) + 1

            if (r - l + 1) == (len(s1)):
                if target_hashmap == curr_hashmap:
                    return True
                curr_hashmap[s2[l]] -= 1
                if not curr_hashmap[s2[l]]:
                    del curr_hashmap[s2[l]]
                l += 1

        return False