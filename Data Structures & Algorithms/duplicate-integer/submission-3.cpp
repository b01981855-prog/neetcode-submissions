class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        int left = 0;
        int right = nums.size() - 1;
        int temp = nums[right];

        while (left < right) {
          if (nums[left] == nums[right] || temp == nums[left]){
            return true;
          }
          else {
            temp = nums[left];
            left += 1;
            }
            
        }
        return false;
    }
};