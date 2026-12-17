/* brute.c -- independent cross-check of exact.c at small n (shares no code with it except the key layout).
 * brute labelled n m       : enumerate ALL 2^C(n,2) labelled graphs on n <= 8 vertices, test F_m-freeness
 *                            naively (every m-subset), print the number of labelled F_m-free graphs per edge count.
 * brute orbits n < dump    : read graphs dumped by exact (lines "level w0 w1 w2", hex), keep level n,
 *                            compute |Aut| by trying all n! permutations, print sum of n!/|Aut| per edge count.
 * The two outputs must agree line by line iff exact's level-n list is a complete irredundant list of
 * F_m-free graphs up to isomorphism. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int n, m;
static int ffree(const unsigned *adj) {
    for (unsigned S = 0; S < (1u << n); S++) {
        if (__builtin_popcount(S) != m) continue;
        int ok = 1;
        for (int v = 0; v < n; v++) if ((S >> v & 1) && __builtin_popcount(adj[v] & S) < 2) { ok = 0; break; }
        if (ok) return 0;
    }
    return 1;
}
static unsigned long long autc; static unsigned A[10]; static int perm[10], used[10];
static void rec(int i) {
    if (i == n) { autc++; return; }
    for (int x = 0; x < n; x++) if (!used[x]) {
        int ok = 1;
        for (int j = 0; j < i; j++) if (((A[i] >> j) & 1) != ((A[x] >> perm[j]) & 1)) { ok = 0; break; }
        if (!ok) continue;
        used[x] = 1; perm[i] = x; rec(i + 1); used[x] = 0;
    }
}
int main(int argc, char **argv) {
    n = atoi(argv[2]);
    unsigned long long cnt[40]; memset(cnt, 0, sizeof cnt);
    if (!strcmp(argv[1], "labelled")) {
        m = atoi(argv[3]); int P = n * (n - 1) / 2; int pa[40], pb[40], q = 0;
        for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) { pa[q] = i; pb[q] = j; q++; }
        for (unsigned long long g = 0; g < (1ULL << P); g++) {
            unsigned adj[10]; memset(adj, 0, sizeof adj);
            for (int b = 0; b < P; b++) if (g >> b & 1) { adj[pa[b]] |= 1u << pb[b]; adj[pb[b]] |= 1u << pa[b]; }
            if (ffree(adj)) cnt[__builtin_popcountll(g)]++;
        }
    } else {
        int lev; unsigned long long w0, w1, w2; unsigned long long fact = 1; for (int i = 2; i <= n; i++) fact *= i;
        while (scanf("%d %llx %llx %llx", &lev, &w0, &w1, &w2) == 4) {
            if (lev != n) continue;
            memset(A, 0, sizeof A);
            for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) { int b = j * (j - 1) / 2 + i; if (w0 >> b & 1) { A[i] |= 1u << j; A[j] |= 1u << i; } }
            autc = 0; memset(used, 0, sizeof used); rec(0);
            if (fact % autc) { printf("BAD AUT\n"); return 1; }
            cnt[__builtin_popcountll(w0)] += fact / autc;
        }
    }
    for (int e = 0; e < 40; e++) if (cnt[e]) printf("%d %llu\n", e, cnt[e]);
    return 0;
}
