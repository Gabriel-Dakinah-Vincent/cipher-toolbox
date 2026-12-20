from cipher_tool.core.base import BaseCipher


class ColumnarTranspositionCipher(BaseCipher):
    """
    Columnar Transposition cipher implementation.
    """

    def __init__(self, key: str = "KEY", pad: bool = True):
        """pad=False keeps spaces and adds no X padding, so text round-trips exactly."""
        self.pad = pad
        self._require_key(key)
        self.key = key.upper()
        self.key_order = self._get_key_order()

    def encrypt(self, text: str) -> str:
        if not self.pad:
            cols = len(self.key)
            return ''.join(text[col::cols] for col in self.key_order)

        # Remove spaces and pad if necessary
        text = text.replace(' ', '')
        while len(text) % len(self.key) != 0:
            text += 'X'
        
        # Create grid
        grid = []
        for i in range(0, len(text), len(self.key)):
            grid.append(list(text[i:i + len(self.key)]))
        
        # Read columns in key order
        result = []
        for col_idx in self.key_order:
            for row in grid:
                result.append(row[col_idx])
        
        return ''.join(result)

    def decrypt(self, text: str) -> str:
        if not self.pad:
            return self._decrypt_unpadded(text)

        cols = len(self.key)
        rows = len(text) // cols
        
        # Create empty grid
        grid = [['' for _ in range(cols)] for _ in range(rows)]
        
        # Fill grid column by column in key order
        idx = 0
        for col_idx in self.key_order:
            for row in range(rows):
                grid[row][col_idx] = text[idx]
                idx += 1
        
        # Read row by row
        result = []
        for row in grid:
            result.extend(row)
        
        return ''.join(result).rstrip('X')

    def _decrypt_unpadded(self, text: str) -> str:
        cols = len(self.key)
        result = [''] * len(text)
        chars = iter(text)
        for col in self.key_order:
            for position in range(col, len(text), cols):
                result[position] = next(chars)
        return ''.join(result)

    def _get_key_order(self):
        return sorted(range(len(self.key)), key=lambda i: self.key[i])