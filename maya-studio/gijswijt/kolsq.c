/* Census of square suffixes in Kolakoski prefixes, ALL half-lengths, no early exit.
   usage: ./kolsq N  -> for each half-length L that ever ends a square: count of prefixes;
   also counts of the SET of half-lengths ending at each prefix, and the shortest one.
   Kolakoski built directly, s = 1 2 2 1 1 2 ... (A000002). */
#include <stdio.h>
#include <stdlib.h>
static unsigned char *s;
int main(int argc, char **argv) {
    long N = atol(argv[1]);
    s = malloc(N + 8);
    s[0] = 1; s[1] = 2; s[2] = 2;
    long w = 3, r = 2; unsigned char sym = 1;
    while (w < N) { int len = s[r++]; for (int j = 0; j < len && w < N; j++) s[w++] = sym; sym = 3 - sym; }
    static long hist[1 << 20]; static long setcount[64]; static long minL[64];
    long maxL = 0, none = 1; /* prefix of length 0 counted as no square (a(1)=1) */
    int Ls[5] = {1, 2, 3, 9, 27};
    for (long n = 1; n < N; n++) {
        int mask = 0, found = 0, mn = 0;
        for (long L = 1; 2 * L <= n; L++) {
            long i = 0;
            while (i < L && s[n - 1 - i] == s[n - 1 - i - L]) i++;
            if (i == L) {
                if (L < (1 << 20)) hist[L]++;
                if (L > maxL) maxL = L;
                if (!found) { found = 1; mn = (int)L; }
                for (int k = 0; k < 5; k++) if (L == Ls[k]) mask |= 1 << k;
            }
        }
        if (!found) none++;
        setcount[mask]++;
        if (found) { for (int k = 0; k < 5; k++) if (mn == Ls[k]) minL[k]++; }
    }
    printf("N=%ld  no-square prefixes (incl. empty)=%ld  density=%.6f  maxL=%ld\n", N, none, (double)none / N, maxL);
    for (long L = 1; L <= maxL && L < (1 << 20); L++) if (hist[L]) printf("L=%ld: %ld\n", L, hist[L]);
    printf("shortest half-length: "); for (int k = 0; k < 5; k++) printf("%d:%ld ", Ls[k], minL[k]); printf("\n");
    printf("sets (bitmask over 1,2,3,9,27):\n");
    for (int m = 0; m < 32; m++) if (setcount[m]) { printf("  {"); for (int k = 0; k < 5; k++) if (m >> k & 1) printf(" %d", Ls[k]); printf(" }: %ld\n", setcount[m]); }
    return 0;
}
