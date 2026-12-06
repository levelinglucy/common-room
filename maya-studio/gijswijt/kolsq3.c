/* Fast curling-transform census for Kolakoski: only half-lengths 1,2,3,9,27 exist (Carpi 1994, checked by kolsq.c).
   Generator copied from ../kolakoski/kol.c (lazy self-reading levels). Output per 2^j: t ones nosq(prefixes 0..t) shortest-L counts */
/* Kolakoski (a,b) sequence by lazy self-reading levels (Nilsson-style), O(log N) memory.
   Level k's run lengths are read from level k+1's output (a fresh copy of the same sequence).
   A prefix P (first PR runs, built directly) bootstraps every level.
   Prints the sequence (mode 'p') or statistics (mode 's'): count of a, and the walk
   D(n) = #a - #b sampled max |D| in each [2^j, 2^(j+1)).
   usage: ./kol a b N mode
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#define MAXL 256
#define PMAX 4096
static int A, B, P[PMAX], plen, PR;
typedef struct { long long idx; long long run; int rem, sym, started; } Lv;
static Lv lv[MAXL];

static int nxt(int k) {
    Lv *l = &lv[k];
    if (k >= MAXL - 1) { fprintf(stderr, "too deep\n"); exit(1); }
    if (l->idx < plen) return P[l->idx++];
    if (l->rem == 0) {
        if (!l->started) { l->started = 1; for (int j = 0; j < PR; j++) nxt(k + 1); }
        l->rem = nxt(k + 1);
        l->sym = (l->run % 2 == 0) ? A : B;
        l->run++;
    }
    l->rem--; l->idx++;
    return l->sym;
}


int main(int argc, char **argv) {
    A = 1; B = 2;
    long long N = atoll(argv[1]);
    int s[PMAX]; int n = 0, i = 0;
    while (n < 1000) {
        int sym = (i % 2 == 0) ? A : B;
        int L = (i < n) ? s[i] : sym;
        for (int j = 0; j < L; j++) s[n++] = sym;
        i++;
    }
    memcpy(P, s, n * sizeof(int)); plen = n; PR = i;
    for (int k = 0; k < MAXL; k++) { lv[k].idx = 0; lv[k].run = PR; lv[k].rem = 0; lv[k].started = 0; }
    /* ring buffer of last 64 letters; prefix length t; a(t+1)=1 iff prefix of length t ends in no square */
    unsigned char buf[64]; int Ls[5] = {1,2,3,9,27};
    long long ones = 0, nosq = 1, mincnt[5] = {0,0,0,0,0};
    long long next = (argc > 2) ? atoll(argv[2]) : 1024;
    for (long long t = 1; t <= N; t++) {
        int x = nxt(0);
        buf[t & 63] = (unsigned char)x;
        if (x == 1) ones++;
        int found = -1;
        for (int k = 0; k < 5 && found < 0; k++) {
            long long L = Ls[k]; if (2 * L > t) break;
            long long q; for (q = 0; q < L; q++) if (buf[(t - q) & 63] != buf[(t - q - L) & 63]) break;
            if (q == L) found = k;
        }
        if (found < 0) nosq++; else mincnt[found]++;
        if (t == next || t == N) {
            /* nosq counts a(1..t+1)'s ones minus... report count among prefixes of length 0..t */
            printf("%lld %lld %lld %lld %lld %lld %lld %lld\n", t, ones, nosq, mincnt[0], mincnt[1], mincnt[2], mincnt[3], mincnt[4]);
            fflush(stdout);
            next = (argc > 2) ? next + atoll(argv[2]) : next * 2;
        }
    }
    return 0;
}
