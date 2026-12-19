class Solution {
public:
    int countSeniors(vector<string>& details) {
        // Solution with unecessary while loop
        // Complexity O(n)
        int amount = 0;

        for (int i = 0; i < size(details); i++) {
            int index = size(details[i]) - 1;
            char left = '0';
            char right = '0';

            while (index > 0) {
                if (index == 12) {
                    right = details[i][index];
                }
                else if (index == 11) {
                    left = details[i][index];
                }

                int age = (left - '0') * 10 + (right - '0');
                
                if (age > 60) {
                    amount++;
                    left = '0';
                    right = '0';
                    index = 0;
                }
                else index--;
            }
        }
        return amount;
    }
};
