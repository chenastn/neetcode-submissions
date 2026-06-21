class Solution {
    public boolean isValid(String s) {
        /**
        notes:
        we can utilize a stack, tracking the open and close characters
        if our open or close character is not in the map, we add it
        otherwise we can check if there is a corresponding open or close character and return
        */
        Stack<Character> stack = new Stack<>();
        Map<Character, Character> map = new HashMap<>();

        map.put(')', '(');
        map.put(']', '[');
        map.put('}', '{');

        for (char c : s.toCharArray()) {
            if (map.containsKey(c)) {
                if (!stack.isEmpty() && stack.peek() == map.get(c)) {
                    stack.pop();
                } else {
                    return false;
                }
            } else {
                stack.push(c);
            }
        }

        return stack.isEmpty();
    }
}
