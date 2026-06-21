class Solution:
    def intToRoman(self, num: int) -> str:
        """
        notes:
        similar to romanToInt, we can simply decode the int value using known roman numeral values

        we can start with creating a map of values where each integer value maps to its roman numeral
        then iterate through the keys of this map, if the num is larger or equal to the key we can subtract that key value from the number and append the roman numeral

        to handle the subtractive cases, we can simply add these mappings to our dictionary
        """
        res = ""
        intToRoman = {
            1000 : "M",
            900 : "CM",
            500 : "D",
            400 : "CD",
            100 : "C",
            90 : "XC",
            50 : "L",
            40 : "XL",
            10 : "X",
            9 : "IX",
            5 : "V",
            4 : "IV",
            1 : "I"
        }

        for val in intToRoman:
            while num >= val:
                num -= val
                res += intToRoman[val]
                
        return res