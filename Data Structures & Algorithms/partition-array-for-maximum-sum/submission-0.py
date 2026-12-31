class Solution:
    def maxSumAfterPartitioning(self, arr: List[int], k: int) -> int:
        n = len(arr)

        dp = [0] *(n+1)

        for i in range(1,n+1):
            curr_max = 0

            for length in range(1,min(i,k)+1):
                curr_max = max(curr_max,arr[i-length])

                partition_sum = curr_max * length
                total = dp[i - length] + partition_sum

                dp[i] = max(dp[i], total)

        return dp[n]
