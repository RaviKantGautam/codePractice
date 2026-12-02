def longest_substring_without_repeating_characters(s):
    i, j = 0, 0
    max_length = 0
    while j < len(s):
        if s[j] in s[i:j]:
            i += 1
        else:
            j += 1
            max_length = max(max_length, j - i)
    return max_length

print(longest_substring_without_repeating_characters("abcabcbb"))
print(longest_substring_without_repeating_characters("bbbbb"))
print(longest_substring_without_repeating_characters("pwwkew"))