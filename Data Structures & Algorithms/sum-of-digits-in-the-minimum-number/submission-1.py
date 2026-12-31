class Solution:
    def sumOfDigits(self, nums: List[int]) -> int:
        # smallest_value = min(nums)

        # if smallest_value == 100:
        #     return 0

        # first_digit = smallest_value // 10
        # second_digit = smallest_value % 10

        # total = first_digit + second_digit

        # if total % 2 == 0:
        #     return 1
        # return 0

        smallest = min(nums)
        total = 0
        for digit in str(smallest):
            total += int(digit)
        return 1 if total % 2 == 0 else 0