/* anneal.c n r secs seed : local search for F_r-free graphs on n vertices (no r-set with induced min degree >= 2)
   with many edges; prints the best edge count found. Independent of the project's solvers. */
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
typedef unsigned int u32;
static int n, r; static u32 A[32];
static int good(u32 W) { u32 t = W; while (t) { int v = __builtin_ctz(t); t &= t - 1; if (__builtin_popcount(A[v] & W) < 2) return 0; } return 1; }
/* does the graph (with edge ab present) contain a good r-set through a and b? enumerate (r-2)-subsets of the rest */
static int bad_through(int a, int b) {
    int oth[32], k = 0; for (int v = 0; v < n; v++) if (v != a && v != b) oth[k++] = v;
    int need = r - 2, idx[32]; if (need > k) return 0; if (need == 0) return good((1u<<a)|(1u<<b));
    for (int i = 0; i < need; i++) idx[i] = i;
    for (;;) { u32 W = (1u << a) | (1u << b); for (int i = 0; i < need; i++) W |= 1u << oth[idx[i]];
        if (good(W)) return 1;
        int i = need - 1; while (i >= 0 && idx[i] == k - need + i) i--; if (i < 0) return 0; idx[i]++; for (int j = i + 1; j < need; j++) idx[j] = idx[j-1] + 1; }
}
static int tryadd(int a, int b) { A[a] |= 1u << b; A[b] |= 1u << a; if (bad_through(a, b)) { A[a] &= ~(1u << b); A[b] &= ~(1u << a); return 0; } return 1; }
static int edges(void) { int e = 0; for (int v = 0; v < n; v++) e += __builtin_popcount(A[v]); return e / 2; }
int main(int argc, char **argv) {
    n = atoi(argv[1]); r = atoi(argv[2]); double secs = atof(argv[3]); srand(atoi(argv[4]));
    clock_t t0 = clock(); int best = 0; int P[600][2]; int np = 0;
    for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) { P[np][0] = a; P[np][1] = b; np++; }
    while ((double)(clock() - t0) / CLOCKS_PER_SEC < secs) {
        for (int v = 0; v < n; v++) A[v] = 0;
        for (int i = np - 1; i > 0; i--) { int j = rand() % (i + 1); int x = P[i][0], y = P[i][1]; P[i][0] = P[j][0]; P[i][1] = P[j][1]; P[j][0] = x; P[j][1] = y; }
        for (int i = 0; i < np; i++) tryadd(P[i][0], P[i][1]);
        int e = edges(); if (e > best) best = e;
        for (int it = 0; it < 3000; it++) {   /* remove 1-2 random edges, re-add greedily in random order; keep if not worse */
            u32 B[32]; for (int v = 0; v < n; v++) B[v] = A[v];
            int rm = 1 + rand() % 2;
            for (int q = 0; q < rm; q++) { int a, b, tries = 0; do { a = rand() % n; b = rand() % n; tries++; } while ((a == b || !(A[a] >> b & 1)) && tries < 1000); if (a != b && (A[a] >> b & 1)) { A[a] &= ~(1u << b); A[b] &= ~(1u << a); } }
            for (int i = np - 1; i > 0; i--) { int j = rand() % (i + 1); int x = P[i][0], y = P[i][1]; P[i][0] = P[j][0]; P[i][1] = P[j][1]; P[j][0] = x; P[j][1] = y; }
            for (int i = 0; i < np; i++) if (!(A[P[i][0]] >> P[i][1] & 1)) tryadd(P[i][0], P[i][1]);
            int e2 = edges(); if (e2 > best) best = e2;
            if (e2 < e && rand() % 10) { for (int v = 0; v < n; v++) A[v] = B[v]; } else e = e2;
        }
    }
    printf("%d\n", best); return 0;
}
