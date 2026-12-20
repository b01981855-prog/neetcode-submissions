class Solution {
    public boolean hasDuplicate(int[] nums) {

        if (nums.length == 0) {
            return false;
        }
        int left = 0;
        int right = nums.length - 1;
        int temp = nums[right];

        while (left < right) {
            if (nums[left] == nums[right] || nums[left] == temp) {
                return true;
            }
            else {
                temp = nums[left];
                left++;
            }
        }
    return false;
    }
}