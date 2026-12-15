"""Các mật mã cổ điển cho bài tập mở rộng (Câu 01)."""


class VigenereCipher:
    def _shift(self, text, key, sign):
        key = [ord(c) - 65 for c in key.upper() if c.isalpha()]
        if not key:
            raise ValueError("Key must contain letters")
        out, i = [], 0
        for ch in text:
            if ch.isalpha() and ch.isascii():
                base = 65 if ch.isupper() else 97
                out.append(chr((ord(ch) - base + sign * key[i % len(key)]) % 26 + base))
                i += 1
            else:
                out.append(ch)
        return "".join(out)

    def encrypt(self, text, key):
        return self._shift(text, key, 1)

    def decrypt(self, text, key):
        return self._shift(text, key, -1)


class RailFenceCipher:
    def _pattern(self, n, rails):
        if rails < 2 or rails >= n:
            return list(range(n))
        pattern, rail, step = [], 0, 1
        for _ in range(n):
            pattern.append(rail)
            if rail == 0:
                step = 1
            elif rail == rails - 1:
                step = -1
            rail += step
        return pattern

    def encrypt(self, text, rails):
        pat = self._pattern(len(text), rails)
        order = sorted(range(len(text)), key=lambda i: (pat[i], i))
        return "".join(text[i] for i in order)

    def decrypt(self, text, rails):
        pat = self._pattern(len(text), rails)
        order = sorted(range(len(text)), key=lambda i: (pat[i], i))
        out = [""] * len(text)
        for pos, idx in enumerate(order):
            out[idx] = text[pos]
        return "".join(out)


class PlayfairCipher:
    def _matrix(self, key):
        seen, letters = set(), []
        for c in (key.upper() + "ABCDEFGHIKLMNOPQRSTUVWXYZ").replace("J", "I"):
            if c.isalpha() and c not in seen:
                seen.add(c)
                letters.append(c)
        return letters  # 25 chữ cái

    def _prepare(self, text):
        text = "".join(c for c in text.upper().replace("J", "I") if c.isalpha() and c.isascii())
        pairs, i = [], 0
        while i < len(text):
            a = text[i]
            b = text[i + 1] if i + 1 < len(text) else "X"
            if a == b:
                pairs.append((a, "X"))
                i += 1
            else:
                pairs.append((a, b))
                i += 2
        return pairs

    def _process(self, pairs, key, d):
        m = self._matrix(key)
        pos = {c: divmod(i, 5) for i, c in enumerate(m)}
        out = []
        for a, b in pairs:
            ra, ca = pos[a]
            rb, cb = pos[b]
            if ra == rb:
                out += [m[ra * 5 + (ca + d) % 5], m[rb * 5 + (cb + d) % 5]]
            elif ca == cb:
                out += [m[((ra + d) % 5) * 5 + ca], m[((rb + d) % 5) * 5 + cb]]
            else:
                out += [m[ra * 5 + cb], m[rb * 5 + ca]]
        return "".join(out)

    def encrypt(self, text, key):
        return self._process(self._prepare(text), key, 1)

    def decrypt(self, text, key):
        text = "".join(c for c in text.upper().replace("J", "I") if c.isalpha() and c.isascii())
        if len(text) % 2:
            raise ValueError("Playfair ciphertext must have even length")
        pairs = [(text[i], text[i + 1]) for i in range(0, len(text), 2)]
        return self._process(pairs, key, -1)


class TranspositionCipher:
    """Columnar transposition với khóa là số cột."""

    def encrypt(self, text, cols):
        if cols < 1:
            raise ValueError("Key must be >= 1")
        return "".join(text[c::cols] for c in range(cols))

    def decrypt(self, text, cols):
        if cols < 1:
            raise ValueError("Key must be >= 1")
        n = len(text)
        rows = -(-n // cols)
        full = n % cols or cols            # số cột đầy đủ
        lens = [rows if c < full else rows - 1 for c in range(cols)]
        cols_txt, p = [], 0
        for L in lens:
            cols_txt.append(text[p:p + L])
            p += L
        return "".join(cols_txt[c][r] for r in range(rows) for c in range(cols) if r < len(cols_txt[c]))
