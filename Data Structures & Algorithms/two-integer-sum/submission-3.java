class Solution {
    public int[] twoSum(int[] nums, int target) {
        /**
        notes:
        we can store a compliment value and check in a seen set, whether our compliment exists
        */
        Map<Integer, Integer> seen = new HashMap<>();

        for (int i = 0; i < nums.length; i++) {
            int comp = target - nums[i];
            if (seen.containsKey(comp)) {
                return new int[]{seen.get(comp), i};
            }

            seen.put(nums[i], i);
        }

        return new int[0];
    }
}
