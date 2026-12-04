class Solution:
    def discountPrices(self, sentence: str, discount: int) -> str:
        result = []
        factor = (100 - discount) / 100

        for word in sentence.split():
            if len(word) > 1 and word[0] == "$" and word[1:].isdigit():
                discounted = int(word[1:]) * factor
                result.append(f"${discounted:.2f}")
            else:
                result.append(word)

        return " ".join(result)
        