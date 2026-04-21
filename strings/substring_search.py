"""
Substring Search Algorithms

Algorithms for finding occurrences of a pattern string within a text string.

Time Complexity varies by algorithm:
    - Naive: O(n * m)
    - KMP: O(n + m)
    - Boyer-Moore: O(n/m) best case, O(n*m) worst case

Use Cases:
    - Text editors (find/replace)
    - Search engines
    - DNA sequence analysis
    - Intrusion detection systems
    - Plagiarism detection
"""

from typing import List


def naive_search(text: str, pattern: str) -> List[int]:
    """
    Naive string matching algorithm.

    Time Complexity: O(n * m) where n = len(text), m = len(pattern)

    Args:
        text: The text to search in
        pattern: The pattern to search for

    Returns:
        List of starting indices where pattern is found

    Examples:
        >>> naive_search("ABABABCABAB", "ABAB")
        [0, 2, 7]
    """
    n = len(text)
    m = len(pattern)

    if m == 0:
        return []

    result = []

    for i in range(n - m + 1):
        match = True
        for j in range(m):
            if text[i + j] != pattern[j]:
                match = False
                break
        if match:
            result.append(i)

    return result


def kmp_search(text: str, pattern: str) -> List[int]:
    """
    Knuth-Morris-Pratt (KMP) string matching algorithm.

    Time Complexity: O(n + m)
    Space Complexity: O(m)

    Args:
        text: The text to search in
        pattern: The pattern to search for

    Returns:
        List of starting indices where pattern is found

    Examples:
        >>> kmp_search("ABABABCABAB", "ABAB")
        [0, 2, 7]
    """
    n = len(text)
    m = len(pattern)

    if m == 0:
        return []

    # Compute LPS (Longest Proper Prefix which is also Suffix) array
    lps = _compute_lps(pattern)

    result = []
    i = 0  # Index for text
    j = 0  # Index for pattern

    while i < n:
        if pattern[j] == text[i]:
            i += 1
            j += 1

        if j == m:
            result.append(i - j)
            j = lps[j - 1]
        elif i < n and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return result


def _compute_lps(pattern: str) -> List[int]:
    """Compute Longest Proper Prefix which is also Suffix array."""
    m = len(pattern)
    lps = [0] * m
    length = 0
    i = 1

    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps


def boyer_moore_search(text: str, pattern: str) -> List[int]:
    """
    Boyer-Moore string matching algorithm.

    Time Complexity: O(n/m) best case, O(n*m) worst case

    Args:
        text: The text to search in
        pattern: The pattern to search for

    Returns:
        List of starting indices where pattern is found

    Examples:
        >>> boyer_moore_search("ABABABCABAB", "ABAB")
        [0, 2, 7]
    """
    n = len(text)
    m = len(pattern)

    if m == 0:
        return []

    # Preprocess bad character heuristic
    bad_char = {}
    for i in range(m):
        bad_char[pattern[i]] = i

    result = []
    i = 0

    while i <= n - m:
        j = m - 1

        while j >= 0 and pattern[j] == text[i + j]:
            j -= 1

        if j < 0:
            result.append(i)
            i += (m - bad_char.get(text[i + m], -1)) if i + m < n else 1
        else:
            char = text[i + j]
            shift = max(1, j - bad_char.get(char, -1))
            i += shift

    return result


def rabin_karp_search(text: str, pattern: str, prime: int = 101) -> List[int]:
    """
    Rabin-Karp string matching algorithm using rolling hash.

    Time Complexity: O(n + m) average, O(n*m) worst case
    Space Complexity: O(1)

    Args:
        text: The text to search in
        pattern: The pattern to search for
        prime: Prime number for hash function

    Returns:
        List of starting indices where pattern is found
    """
    n = len(text)
    m = len(pattern)

    if m == 0:
        return []
    if m > n:
        return []

    d = 256  # Number of characters in the alphabet
    h = 1
    for _ in range(m - 1):
        h = (h * d) % prime

    # Calculate hash for pattern and first window of text
    pattern_hash = 0
    text_hash = 0

    for i in range(m):
        pattern_hash = (d * pattern_hash + ord(pattern[i])) % prime
        text_hash = (d * text_hash + ord(text[i])) % prime

    result = []

    for i in range(n - m + 1):
        if pattern_hash == text_hash:
            if text[i:i + m] == pattern:
                result.append(i)

        if i < n - m:
            text_hash = (d * (text_hash - ord(text[i]) * h) + ord(text[i + m])) % prime
            if text_hash < 0:
                text_hash += prime

    return result