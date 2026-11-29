# Solution history
# 1. Count enumeration with rollback.
# 2. Count enumeration with copied paths.
# 3. One-at-a-time backtracking with a start index (current).
class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        result = []

        def search(start, remaining, combination):
            if remaining == 0:
                result.append(combination.copy())
                return

            if remaining < 0:
                return

            for index in range(start, len(candidates)):
                value = candidates[index]

                combination.append(value)
                search(index, remaining - value, combination)
                combination.pop()

        search(0, target, [])
        return result

