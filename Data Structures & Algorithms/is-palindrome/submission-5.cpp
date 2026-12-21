class Solution {
public:
    bool isPalindrome(string s) {
        int left = 0;
        int right = size(s) - 1;

        while (left < right) {
        
            if (!std::isalnum(static_cast<unsigned char>(s[left]))){
                left++;
                continue;
            }
            if (!std::isalnum(static_cast<unsigned char>(s[right]))) {
                right--;
                continue;
            }
                
            if(static_cast<char>(std::tolower(static_cast<unsigned char>(s[left]))) != static_cast<char>(std::tolower(static_cast<unsigned char>(s[right])))) {
                return false;
                }
            else 
            {
            left++;
            right--;
            }
        }     
    return true;
    }
};