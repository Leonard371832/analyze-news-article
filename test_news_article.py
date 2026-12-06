
from pythonAssessment import (
    count_specific_word,
    identify_most_common_word,
    calculate_average_word_length,
    count_paragraphs,
    count_sentences
)

# Test 1: Specific word count
assert count_specific_word("Apple pineapple APPLE", "apple") == 3
assert count_specific_word("banana orange banana", "banana") == 2
assert count_specific_word("Hello world", "python") == 0
assert count_specific_word("", "apple") == 0

print("TEST 1 PASSED: Specific word count")


# Test 2: Most common word
assert identify_most_common_word(
    "apple banana apple orange banana apple"
) == "apple"

assert identify_most_common_word("") is None

print("Test 2 Passed: Most common word")

# Test 3: Average word length 
assert calculate_average_word_length("Apple is good!") == 11/3
assert calculate_average_word_length("cat dog") == 3.0
assert calculate_average_word_length("") == 0.0

print("TEST 3 PASSED: Average word length")

# Test 4: Paragraph count
assert count_paragraphs(
    "First paragraph.\n\nSecond paragraph.\n\nThird paragraph."
) == 3

assert count_paragraphs("") == 1

print("Test 4 Passed: Paragraph count")

# Test 5: Sentence count
assert count_sentences("Hello. How are you? Great!") == 3
assert count_sentences("") == 1

print("Test 5 Passed: Sentence count")

print("\nAll Function Test Passed")

