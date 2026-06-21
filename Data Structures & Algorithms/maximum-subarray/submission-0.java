class Solution {
    public int maxSubArray(int[] nums) {
        /**
        notes:
        we can use a greedy kadane's algorithm to count while acknowleding dead weight from negative numbers
        */
        int r = nums[0];
        int currSum = 0;

        for (int num : nums) {
            if (currSum < 0) {
                currSum = 0;
            }
            currSum += num;
            r = Math.max(r, currSum);
        }

        return r;
    }
}
