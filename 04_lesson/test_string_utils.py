import pytest
from string_utils import StringUtils



class TestStringUtils:

    # 1. Тесты для reverse
    def test_reverse_positive_normal(self):
        """Позитивный: обычная непустая строка"""
        assert StringUtils.reverse("Тест") == "теСТ"

    def test_reverse_positive_numbers(self):
        """Позитивный: строка из цифр"""
        assert StringUtils.reverse("123") == "321"

    def test_reverse_empty_string(self):
        """Негативный: пустая строка"""
        assert StringUtils.reverse("") == ""

    def test_reverse_whitespace(self):
        """Негативный: строка с пробелом"""
        assert StringUtils.reverse(" ") == " "

    def test_reverse_none(self):
        """Негативный: None"""
        assert StringUtils.reverse(None) is None


    def test_reverse_with_spaces(self):
        """Позитивный: строка с пробелами"""
        assert StringUtils.reverse("04 апреля 2023") == "3202 арелпа 40"



    # 2. Тесты для is_palindrome
    def test_is_palindrome_positive_simple(self):
        """Позитивный: простой палиндром"""
        assert StringUtils.is_palindrome("аба") is True

    def test_is_palindrome_positive_with_spaces(self):
        """Позитивный: палиндром с пробелами"""
        assert StringUtils.is_palindrome("А роза упала на лапу Азора") is True

    def test_is_palindrome_empty(self):
        """Негативный: пустая строка (считается палиндромом по логике)"""
        assert StringUtils.is_palindrome("") is True

    def test_is_palindrome_whitespace(self):
        """Негативный: строка из пробелов"""
        assert StringUtils.is_palindrome("   ") is True

    def test_is_palindrome_none(self):
        """Негативный: None"""
        assert StringUtils.is_palindrome(None) is False

    def test_is_palindrome_negative(self):
        """Позитивный: не палиндром"""
        assert StringUtils.is_palindrome("привет") is False



    # 3. Тесты для count_words
    def test_count_words_positive_normal(self):
        """Позитивный: обычная строка с словами"""
        assert StringUtils.count_words("Привет мир") == 2

    def test_count_words_positive_numbers(self):
        """Позитивный: слова с цифрами"""
        assert StringUtils.count_words("Версия 2023") == 2

    def test_count_words_empty(self):
        """Негативный: пустая строка"""
        assert StringUtils.count_words("") == 0

    def test_count_words_whitespace(self):
        """Негативный: строка только из пробелов"""
        assert StringUtils.count_words("   ") == 0

    def test_count_words_none(self):
        """Негативный: None"""
        assert StringUtils.count_words(None) == 0

    def test_count_words_with_extra_spaces(self):
        """Позитивный: строка с лишними пробелами"""
        assert StringUtils.count_words("Слово    и    ещё   одно") == 4



    # 4. Тесты для to_snake_case
    def test_to_snake_case_positive_camel(self):
        """Позитивный: CamelCase → snake_case"""
        assert StringUtils.to_snake_case("CamelCase") == "camel_case"

    def test_to_snake_case_positive_with_spaces(self):
        """Позитивный: строка с пробелами"""
        assert StringUtils.to_snake_case("Hello World") == "hello_world"

    def test_to_snake_case_empty(self):
        """Негативный: пустая строка"""
        assert StringUtils.to_snake_case("") == ""

    def test_to_snake_case_whitespace(self):
        """Негативный: строка из пробелов"""
        assert StringUtils.to_snake_case("   ") == ""

    def test_to_snake_case_none(self):
        """Негативный: None"""
        assert StringUtils.to_snake_case(None) == ""

    def test_to_snake_case_numbers(self):
        """Позитивный: строка с цифрами"""
        assert StringUtils.to_snake_case("User1Profile") == "user1_profile"



    # 5. Тесты для remove_punctuation
    def test_remove_punctuation_positive_normal(self):
        """Позитивный: строка с знаками препинания"""
        assert StringUtils.remove_punctuation("Привет, мир!") == "Привет мир"

    def test_remove_punctuation_positive_numbers(self):
        """Позитивный: строка с цифрами и пунктуацией"""
        assert StringUtils.remove_punctuation("Дата: 04.04.2023!") == "Дата 04042023"

    def test_remove_punctuation_empty(self):
        """Негативный: пустая строка"""
        assert StringUtils.remove_punctuation("") == ""

    def test_remove_punctuation_whitespace(self):
        """Негативный: строка из пробелов и пунктуации"""
        assert StringUtils.remove_punctuation(" . , ! ") == "   "

    def test_remove_punctuation_none(self):
        """Негативный: None"""
        assert StringUtils.remove_punctuation(None) == ""

    def test_remove_punctuation_only_punct(self):
        """Негативный: только знаки препинания"""
        assert StringUtils.remove_punctuation("!@#$%") == ""
