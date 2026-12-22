class Solution {
    public int majorityElement(int[] nums) {
        HashMap<Integer, Integer> seen = new HashMap<>();

        for (int i = 0; i < nums.length; i++) {
            seen.put(nums[i], seen.getOrDefault(nums[i], 0) + 1);

            if (seen.get(nums[i]) > nums.length / 2) {
                return nums[i];
            }  
        }
    return -1;
    }
}