// Labelled brute force: counts F_m-free labelled graphs on n vertices per edge number.
// Builds vertex by vertex (F_m-freeness is hereditary), testing every m-subset containing the new
// vertex naively.  No code shared with gen.c.  usage: brute2 n m
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int n, m; static double cnt[64]; static uint32_t adj[16];
static int bad_with_new(int j) { /* vertices 0..j, new vertex j: some m-set containing j with min deg>=2? */
    if (j + 1 < m) return 0;
    for (uint32_t S = 0; S < (1u << j); S++) {
        if (__builtin_popcount(S) != m - 1) continue;
        uint32_t T = S | (1u << j); int ok = 1;
        for (int v = 0; v <= j && ok; v++) if ((T >> v) & 1) if (__builtin_popcount(adj[v] & T) < 2) ok = 0;
        if (ok) return 1;
    }
    return 0;
}
static void rec(int j, int e) {
    if (j == n) { cnt[e]++; return; }
    for (uint32_t N = 0; N < (1u << j); N++) {
        adj[j] = N; for (int v = 0; v < j; v++) if ((N >> v) & 1) adj[v] |= 1u << j;
        if (!bad_with_new(j)) rec(j + 1, e + __builtin_popcount(N));
        for (int v = 0; v < j; v++) adj[v] &= ~(1u << j);
        adj[j] = 0;
    }
}
int main(int c, char **v) { n = atoi(v[1]); m = atoi(v[2]); rec(0, 0); for (int e = 0; e < 64; e++) if (cnt[e] > 0) printf("E %d labelled %.0f\n", e, cnt[e]); return 0; }
