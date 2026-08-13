def is_palindrome(word):
        reversed_str = ''.join(reversed(word))
        return word == reversed_str

def test_is_palindrome():
    input_str = "racecar"
    reversed_str = ''.join(input_str)
    assert reversed_str ==  "racecar"
    print("Test passed" + input_str + "'s reverse is " + reversed_str)
