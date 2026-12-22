class Solution {
public:
    bool divideArray(vector<int>& nums) {
        std::sort(nums.begin(), nums.end());
        int count = 0;
        int i = 0;

        while (i < size(nums)) {    
            for (int j = i + 1; j < size(nums); j++) {
                if (nums[i] == nums[j]) {
                    i = j;
                    count++;
                    break;
                }
            }
            i++;
        }      
    if (count == size(nums) / 2) {
        return true;
        }
    else return false;  
    }
};