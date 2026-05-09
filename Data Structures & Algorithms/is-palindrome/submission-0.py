class Solution:
    def isPalindrome(self, s: str) -> bool:
        value = re.sub(r'[^a-zA-Z0-9]', '', s).lower()
        value_reverse = value[::-1]
        if value == value_reverse:
            return True
        else:
            return False

        