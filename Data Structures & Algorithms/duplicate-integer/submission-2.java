class Solution {
    public boolean hasDuplicate(int[] nums) {
        /**
        notes:
        we can add values from the array iteratively to a set
        if the number we are adding is already in the set, then return true
        */
        Set<Integer> set = new HashSet<>();

        for (int i = 0; i < nums.length; i++) {
            if (!set.add(nums[i])) {
                return true;
            }
        }

        return false;
    }
}