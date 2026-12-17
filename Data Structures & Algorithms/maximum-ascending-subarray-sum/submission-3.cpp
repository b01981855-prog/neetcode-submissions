class Solution {
public:
    int maxAscendingSum(vector<int>& nums) {
        
        int currentSum = nums[0];
        int maxSum = currentSum;

        for (int i = 1; i < size(nums); i++) {

            if (nums[i] > nums[i - 1]) {
                currentSum = currentSum + nums[i];
            }
            else {
                currentSum = nums[i];
            }

            if (currentSum > maxSum) {
                maxSum = currentSum;
            }
        }
    return maxSum;
    }
};