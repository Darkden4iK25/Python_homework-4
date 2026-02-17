class StringUtils:

    @staticmethod
    def reverse(s):
        if s is None:
            return None
        return s[::-1]

    @staticmethod
    def is_palindrome(s):
        if s is None:
            return False
        cleaned = ''.join(c.lower() for c in s if c.isalnum())
        return cleaned == cleaned[::-1]

    @staticmethod
    def count_words(s):
        if s is None:
            return 0
        return len([word for word in s.split() if word.strip()])


    @staticmethod
    def to_snake_case(s):
        if s is None:
            return ""
        result = []
        for i, c in enumerate(s):
            if c.isupper() and i > 0 and (s[i-1].islower() or s[i-1].isdigit()):
                result.append('_')
            result.append(c.lower())
        return ''.join(result).replace(' ', '_').replace('-', '_')


    @staticmethod
    def remove_punctuation(s):
        if s is None:
            return ""
        return ''.join(c for c in s if c.isalnum() or c.isspace())
