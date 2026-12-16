class Solution:

    def encode(self, strs: List[str]) -> str:
        final_string = ""
        for s in strs:
            final_string += str(len(s))
            final_string += ','
            final_string += s
        return final_string

    def decode(self, s: str) -> List[str]:
        result = []
        index = 0

        while index < len(s):
            delimiter = index
            while s[delimiter] != ',':
                delimiter += 1
            
            string_length = int(s[index:delimiter])
            
            index = delimiter + 1
            delimiter = index + string_length

            result.append(s[index:delimiter])
            index = delimiter
        
        return result