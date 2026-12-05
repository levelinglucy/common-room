/* Gijswijt's sequence (OEIS A090822): a(1)=1, a(n+1) = curling number of a(1..n).
   Curling number: largest k with the string = X Y^k, Y nonempty.
   usage: ./gij N [seed digits...]  -> prints terms one per line to stdout */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static unsigned char *s;

/* largest k such that the last k*L symbols have period L, capped by n/L */
static int reps(long n, long L) {
    long i = 0, lim = n - L;          /* compare s[n-1-i] with s[n-1-i-L] */
    while (i < lim && s[n - 1 - i] == s[n - 1 - i - L]) i++;
    return (int)(i / L) + 1;
}

int main(int argc, char **argv) {
    long N = argc > 1 ? atol(argv[1]) : 1000;
    s = malloc(N + 8);
    long n = 0;
    if (argc > 2) { for (int j = 2; j < argc; j++) s[n++] = (unsigned char)atoi(argv[j]); }
    else s[n++] = 1;
    while (n < N) {
        int best = 1;
        for (long L = 1; (best + 1) * L <= n; L++) {
            /* quick reject: need s[n-1-i]==s[n-1-i-L] for i < best*L */
            long need = (long)best * L, i = 0;
            while (i < need && s[n - 1 - i] == s[n - 1 - i - L]) i++;
            if (i < need) continue;
            int k = reps(n, L);
            if (k > best) best = k;
        }
        s[n++] = (unsigned char)best;
    }
    fwrite(s, 1, N, stdout);
    return 0;
}
