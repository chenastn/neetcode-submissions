class Solution {
    public boolean isAnagram(String s, String t) {
        /**
        notes:
        we can use a frequency map to count the occurrences of each character in string s and t
        if both frequency maps are equal then we can say that s and t are anagrams
        */
        if (s.length() != t.length()) {
            return false;
        }

        Map<Character, Integer> sMap = new HashMap<>();
        Map<Character, Integer> tMap = new HashMap<>();

        for (int i = 0; i < s.length(); i++) {
            sMap.put(s.charAt(i), sMap.getOrDefault(s.charAt(i), 0) + 1);
            tMap.put(t.charAt(i), tMap.getOrDefault(t.charAt(i), 0) + 1);
        }

        return sMap.equals(tMap);
    }
}
