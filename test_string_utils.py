from string_utils import reverse_words, count_vowels, is_palindrome

class TestReverseWords:


    def test_two_words(self):
        assert reverse_words("Hello World") == "World Hello"
        
    def test_three_words(self):
        assert reverse_words("A B C") == "C B A"
    
    def test_single_word(self):
        assert reverse_words("Hello") == "Hello"
    
    def test_empty_string(self):
        assert reverse_words("") == ""
    
    def test_multiple_spaces(self):
        assert reverse_words("  Hello   World  ") == "World Hello"
    
    def test_with_numbers(self):
        assert reverse_words("Hello 123") == "123 Hello"


class TestCountVowels:
    
    def test_normal_string(self):
        assert count_vowels("Hello") == 2
    
    def test_all_vowels(self):
        assert count_vowels("aeiou") == 5
      
    
    def test_empty_string(self):
        assert count_vowels("") == 0

    def test_no_vowels(self):
        assert count_vowels("rhythm") == 0

    
    def test_uppercase_vowels(self):
        assert count_vowels("HELLO") == 2

    def test_mixed_case(self):
        assert count_vowels("HeLLo") == 2
    
    def test_numbers_and_symbols(self):
        assert count_vowels("h3ll0!@#") == 0



class TestIsPalindrome:
    
    def test_palindrome(self):
        assert is_palindrome("racecar") == True

    def test_not_palindrome(self):
        assert is_palindrome("hello") == False

    def test_empty_string(self):
        assert is_palindrome("") == True

    def test_single_character(self):
        assert is_palindrome("a") == True
    
    def test_mixed_case(self):
        assert is_palindrome("RaceCar") == True
    
    def test_with_spaces(self):
        assert is_palindrome("race car") == True
    
    def test_uppercase_palindrome(self):
        assert is_palindrome("MADAM") == True