class Solution {
    public int lengthOfLongestSubstring(String s) {
        int length = 0;
        int longestSubArray = 0;
        Set<Character> set = new HashSet<>();

        for (int index = 0; index < s.length(); index++) {
            while (set.contains(s.charAt(index))) {
                set.remove(s.charAt(length));
                length++;
            }
            int window = (index - length) + 1;
            if (window > longestSubArray) {
                longestSubArray = window;
            }
            set.add(s.charAt(index));
        }
        return longestSubArray;
    }
}