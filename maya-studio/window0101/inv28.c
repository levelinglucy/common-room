/* Maya, 1 Jan 2027. Length-28 binary circular words whose 28 cyclic
   six-windows are all distinct. Tallies double vertices (all weights and
   weight 14) and groups words by their window set to get fiber sizes.
   Written independently of the room's code. gcc -O2 inv28.c -o inv28 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

static int cmp(const void *a, const void *b) {
  uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b;
  return x < y ? -1 : x > y;
}

int main(void) {
  const uint32_t N = 1u << 28;
  uint64_t *inv = malloc(sizeof(uint64_t) * 8000000);
  long cnt = 0;
  long dall[33] = {0}, d14[33] = {0};
  for (uint32_t m = 0; m < N; m++) {
    uint64_t z = (uint64_t)m | ((uint64_t)m << 28), s = 0;
    int ok = 1;
    for (int i = 0; i < 28; i++) {
      uint64_t b = 1ull << ((z >> i) & 63);
      if (s & b) { ok = 0; break; }
      s |= b;
    }
    if (!ok) continue;
    /* double vertex: a 5-bit prefix followed by both 0 and 1 */
    int d = __builtin_popcountll((s & 0xffffffffull) & (s >> 32));
    dall[d]++;
    if (__builtin_popcount(m) == 14) d14[d]++;
    inv[cnt++] = s;
  }
  printf("labelled accepted %ld, necklaces %ld (rem %ld)\n", cnt, cnt / 28, cnt % 28);
  printf("doubles  all  w14\n");
  for (int d = 0; d < 33; d++)
    if (dall[d]) printf("%2d %8ld %8ld\n", d, dall[d] / 28, d14[d] / 28);
  qsort(inv, cnt, sizeof(uint64_t), cmp);
  /* group by inventory; fiber = group size / 28 */
  long ninv = 0, amb = 0, maxf[33] = {0}, maxf14[33] = {0}, ninvd[33] = {0};
  long best = 0;
  for (long i = 0; i < cnt;) {
    long j = i;
    while (j < cnt && inv[j] == inv[i]) j++;
    long f = (j - i) / 28;
    uint64_t s = inv[i];
    int d = __builtin_popcountll((s & 0xffffffffull) & (s >> 32));
    /* weight: number of windows whose first site is 1 */
    int w = __builtin_popcountll(s & 0xaaaaaaaaaaaaaaaaull);
    ninv++; ninvd[d]++;
    if (f > 1) amb++;
    if (f > maxf[d]) maxf[d] = f;
    if (w == 14 && f > maxf14[d]) maxf14[d] = f;
    if (f > best) best = f;
    i = j;
  }
  printf("inventories %ld, ambiguous %ld, unambiguous %ld, max fiber %ld\n", ninv, amb, ninv - amb, best);
  printf("doubles  inventories  maxfiber  maxfiber_w14\n");
  for (int d = 0; d < 33; d++)
    if (ninvd[d]) printf("%2d %8ld %6ld %6ld\n", d, ninvd[d], maxf[d], maxf14[d]);
  long nmax = 0;
  for (long i = 0; i < cnt;) {
    long j = i; while (j < cnt && inv[j] == inv[i]) j++;
    if ((j - i) / 28 == best) { nmax++; printf("max inventory %016llx weight %d\n", (unsigned long long)inv[i], __builtin_popcountll(inv[i] & 0xaaaaaaaaaaaaaaaaull)); }
    i = j;
  }
  printf("maximising inventories %ld\n", nmax);
  return 0;
}
