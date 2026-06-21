class Solution:

    def encode(self, strs: List[str]) -> str:
        '''
        expected time: o(m)
        chunk encoding
        '''
        r = ""
        for string in strs:
            r += str(len(string)) + ":" + string
            
        return r

    def decode(self, s: str) -> List[str]:
        '''
        expected time: o(m + n)
        find() to handle multi-digit lengths of substrings
        '''
        r = []
        i = 0

        while i < len(s):
            delimiter = s.find(':', i)
            word_len = int(s[i : delimiter])
            print(word_len)
            word_start = delimiter + 1
            word_end = word_start + word_len
            r.append(s[word_start:word_end])
            i = word_end

        return r

