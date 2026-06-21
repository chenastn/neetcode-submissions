class Solution {
    public boolean isPalindrome(String s) {
        /**
        notes:
        we can use a two pointer approach at both ends of the string, iterating towards the middle as we compare characters
        */
        int l = 0, r = s.length() - 1;

        while (l < r) {
            char lchar = Character.toLowerCase(s.charAt(l));
            char rchar = Character.toLowerCase(s.charAt(r));

            if (!Character.isLetterOrDigit(lchar)) {
                l++;
                continue;
            }

            if (!Character.isLetterOrDigit(rchar)) {
                r--;
                continue;
            }

            if (lchar != rchar) {
                return false;
            }

            l++;
            r--;
        }

        return true;
    }
}
