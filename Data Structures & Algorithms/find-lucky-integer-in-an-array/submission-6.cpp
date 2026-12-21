class Solution {
public:
    int findLucky(vector<int>& arr) {
        int maxLuckyNumber = -1;
        int index = 0;

        while (index < size(arr)) {
            int count = std::count(arr.begin(), arr.end(), arr[index]);

            if (count == arr[index]) {
                int luckyNumber = arr[index];
                if (luckyNumber > maxLuckyNumber) maxLuckyNumber = luckyNumber;
            }
            index++;
        }
        return maxLuckyNumber;
    }
};