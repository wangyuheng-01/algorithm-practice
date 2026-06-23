"""
有效的括号
给定一个只包括 '('、')'、'{'、'}'、'['、']' 的字符串，判断是否有效。
示例: "()[]{}" → True,  "([)]" → False
"""
def is_valid(s):
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in pairs:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
        else:
            stack.append(ch)
    return not stack

if __name__ == '__main__':
    tests = [("()", True), ("()[]{}", True), ("([)]", False), ("{[]}", True)]
    for s, expected in tests:
        result = is_valid(s)
        print(f"'{s}' → {result} (期望: {expected})")
        assert result == expected
    print("全部通过!")
