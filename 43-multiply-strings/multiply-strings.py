class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        result = [0] * (len(num1) + len(num2))
        for i in range(len(num1)-1,-1,-1) :
            for j in range(len(num2)-1,-1,-1) :
                pos = i + j + 1
                result[pos] += int(num1[i]) * int(num2[j])
                total = result[pos]
                result[pos] = total % 10
                result[pos - 1] += total // 10
        return ''.join(str(v) for v in result).lstrip('0') or '0'