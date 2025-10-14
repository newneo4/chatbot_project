def clean_text(text):
    text = text.lower()
    replacements = {
        "á": "a", "é": "e", "í": "i", "ó": "o", "ú": "u",
        "ü": "u", "ñ": "n"
    }
    for k, v in replacements.items():
        text = text.replace(k, v)

    for ch in "¿?¡!.,;:()[]{}\"'":
        text = text.replace(ch, "")

    while "  " in text:
        text = text.replace("  ", " ")

    return text.strip()

def split_by_connectors(text):
    connectors = [" y ", " o ", " pero ", " además "]
    for c in connectors:
        if c in text:
            return [p.strip() for p in text.split(c) if p.strip()]
    return [text.strip()]

def levenshtein(a, b):
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            cost = 0 if a[i - 1] == b[j - 1] else 1
            dp[i][j] = min(
                dp[i - 1][j] + 1,
                dp[i][j - 1] + 1,
                dp[i - 1][j - 1] + cost
            )
    return dp[m][n]

def find_best_match(word, words_dict):
    best_match = None
    best_score = float("inf")
    for w in words_dict:
        dist = levenshtein(word, w)
        if dist < best_score:
            best_score = dist
            best_match = w
    if best_match and best_score <= max(2, len(word) // 3):
        return words_dict[best_match]
    return "No entiendo esa palabra."
