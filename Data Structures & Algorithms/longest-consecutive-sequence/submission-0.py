class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashset = set(nums)
        # print("hashset", hashset)
        longest = 0
        for num in hashset:
            if num - 1 not in hashset: #num보다 1작은 숫자 없으면 num이 시작점
                curr_len = 1
                while num + 1 in hashset:
                    num += 1
                    curr_len += 1
                if curr_len > longest:
                    longest = curr_len
        return longest