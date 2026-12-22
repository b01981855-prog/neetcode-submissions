class Solution {
    public int countConsistentStrings(String allowed, String[] words) {
        Set<Character> seen = new HashSet<>();

        for (char c : allowed.toCharArray()) {
            seen.add(c);
        }
        int res = words.length;
        for (String w : words) {
            for (char c : w.toCharArray()) {
                if (!seen.contains(c)) {
                    res--;
                    break;
                }
            }
        }
        return res;
    }
}