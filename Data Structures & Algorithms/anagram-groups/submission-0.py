class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        '''
        notes:

        able to be done O(m * n) time, where m is the number of strings and n is the length of the longest string

        we should look at frequency of characters since we are dealing with anagrams

        an array of size 26 counting frequency of each character can be used as a key to our hash map

        we are using lowercase characters only

        naieve solution:
        group each string by some hash function based on the characters in the string
        '''

        r = defaultdict(list)

        for string in strs:
            letters = [0] * 26
            for character in string:
                letters[ord(character) - 97] += 1
            r[tuple(letters)].append(string)
        return list(r.values())