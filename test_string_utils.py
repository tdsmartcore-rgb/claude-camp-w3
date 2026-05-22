from string_utils import reverse_words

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

        