/* Curling transform of Thue-Morse (A093914) or Kolakoski (A093921) restricted to squares
   (both words are cube-free so a(n) in {1,2}).
   usage: ./curl tm|kol N mode
   mode b = brute force over all half-lengths L (O(N^2) worst case, early reject)
   mode f = Thue-Morse only, half-lengths 2^k and 3*2^k only
   Output: per octave, count of 1's among a(1..2^m); and with mode b also writes
   the set of half-lengths L seen for TM to stderr summary. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static unsigned char *s;

static int tm(long i) { return __builtin_popcountl(i) & 1; }

static void kolakoski(long N) {
    /* direct construction: s[0..] = 1 2 2 1 1 2 ... */
    s[0] = 1; s[1] = 2; s[2] = 2;
    long w = 3, r = 2; unsigned char sym = 1;
    while (w < N) {
        int len = s[r++];
        for (int j = 0; j < len && w < N; j++) s[w++] = sym;
        sym = 3 - sym;
    }
}

/* does s[0..n) end in a square of half-length L ? */
static int sq(long n, long L) {
    if (2 * L > n) return 0;
    for (long i = 0; i < L; i++) if (s[n - 1 - i] != s[n - 1 - i - L]) return 0;
    return 1;
}

int main(int argc, char **argv) {
    int iskol = strcmp(argv[1], "kol") == 0;
    long N = atol(argv[2]);
    char mode = argv[3][0];
    s = malloc(N + 8);
    if (iskol) kolakoski(N); else for (long i = 0; i < N; i++) s[i] = tm(i);
    static long Lhist[64];
    long ones = 1; /* a(1) = 1 */
    long nextpow = 2;
    FILE *seq = argc > 4 ? fopen(argv[4], "wb") : NULL;
    if (seq) fputc(1, seq);
    for (long n = 1; n < N; n++) {   /* a(n+1) from prefix s[0..n) */
        int two = 0;
        if (mode == 'b') {
            for (long L = 1; 2 * L <= n; L++) if (sq(n, L)) {
                two = 1;
                if (!iskol) { long x = L; while (!(x & 1)) x >>= 1; Lhist[x < 63 ? x : 63]++; }
            }
        } else {
            for (long p = 1; 2 * p <= n && !two; p <<= 1) if (sq(n, p) || (6 * p <= n && sq(n, 3 * p))) two = 1;
        }
        if (seq) fputc(two ? 2 : 1, seq);
        if (!two) ones++;
        if (n + 1 == nextpow) {
            printf("m=%d  N=%ld  ones=%ld  6*ones-N=%ld  density=%.9f\n",
                   __builtin_ctzl(nextpow), nextpow, ones, 6 * ones - nextpow, (double)ones / nextpow);
            nextpow <<= 1;
        }
    }
    if (seq) fclose(seq);
    if (mode == 'b' && !iskol) {
        fprintf(stderr, "odd parts of square half-lengths seen (TM):");
        for (int x = 1; x < 64; x++) if (Lhist[x]) fprintf(stderr, " %d:%ld", x, Lhist[x]);
        fprintf(stderr, "\n");
    }
    return 0;
}
