def cyclic_necklaces(N, K):
    alphabet = range(K)
    def is_valid(seq):
        s = tuple(seq)
        for i in range(1, N):
            if s == s[i:] + s[:i]:
                return False
        return True
    def extend(curr):
        if len(curr) == N:
            if is_valid(curr):
                yield tuple(curr)
            return
        for a in alphabet:
            yield from extend(curr + [a])
    return list(extend([]))
r=cyclic_necklaces(4,2);print(len(r),r)
