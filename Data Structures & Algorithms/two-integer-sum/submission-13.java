class Solution {
    public int[] twoSum(int[] nums, int target) {
             
        int[] res = new int[2];

        for (int i = 0; i < nums.length - 1; i++) {
            int right = nums.length - 1;
            while (i < right) {
                if (nums[i] + nums[right] == target) {
                res[0] = i;
                res[1] = right;
                break;
            }
            else right--;
            }
            
        }
    return res;
    }
}
