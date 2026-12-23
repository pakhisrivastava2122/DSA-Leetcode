
class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        freq = {}

        # Count frequency of each element
        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        # Find maximum frequency
        max_freq = max(freq.values())

        # Count total occurrences of maximum frequency elements
        count = 0

        for value in freq.values():
            if value == max_freq:
                count += value

        return count
