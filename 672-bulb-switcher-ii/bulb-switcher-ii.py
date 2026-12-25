class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        if presses == 0:
            return 1

        m = min(n, 3)
        full_mask = (1 << m) - 1

        buttons = (
            full_mask,
            0b010 & full_mask,
            0b101 & full_mask,
            0b001 & full_mask,
        )

        seen = set()
        for mask in range(16):
            used = mask.bit_count()
            if used <= presses and (presses - used) % 2 == 0:
                state = full_mask
                for i in range(4):
                    if (mask >> i) & 1:
                        state ^= buttons[i]
                seen.add(state)

        return len(seen)           