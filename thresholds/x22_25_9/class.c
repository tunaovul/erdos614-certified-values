/* exact.c -- exhaustive generation for Erdos #614 (complement form).
 *
 * ex*(n,m) = max edges of an n-vertex graph H with no m-set S such that H[S] has min degree >= 2
 * ("F_m-free").  f(n,k) = C(n,2) - ex*(n,k+2).
 *
 * Usage: exact n m E U_1 ... U_{n-1} [first]
 *   Decides whether an F_m-free graph on n vertices with >= E edges exists and reports the
 *   maximum edge count found (all such graphs are enumerated at the last level).
 *   U_j = a PROVEN upper bound for ex*(j,m), j < n (C(j,2) is always valid).
 *   "first": stop at the first witness.
 *
 * Method: vertex extension by a minimum-degree vertex with isomorph rejection
 * (canonical form + hash set), pruned by a feasibility table on (level, edges, min degree).
 * See ../materials/exact_1.md for the soundness proof.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#ifndef KW
#define KW 3            /* key words: 3 -> n <= 20, 8 -> n <= 32 */
#endif
#define MAXN 32
#define MAXE 500
typedef struct { uint64_t w[KW]; } Key;

static int n_target, M, E_target;
static int U[MAXN + 1];
static unsigned char feas[MAXN + 2][MAXE + 40][MAXN + 2];
static int first_only = 0;

/* ---------- canonical form ---------- */
static int N;                 /* current number of vertices */
static uint32_t A[MAXN];      /* adjacency */
static Key bestkey; static int havebest; static int bestp[MAXN];
static int uf[MAXN];
static int uffind(int x) { while (uf[x] != x) { uf[x] = uf[uf[x]]; x = uf[x]; } return x; }

static inline int keycmp(const Key *a, const Key *b) {
    for (int i = KW - 1; i >= 0; i--) if (a->w[i] != b->w[i]) return a->w[i] < b->w[i] ? -1 : 1;
    return 0;
}

/* equitable refinement of an ordered partition; order of new cells depends only on counts */
static void refine(uint32_t *cells, int *pnc) {
    int nc = *pnc;
restart:
    for (int s = 0; s < nc; s++) {
        uint32_t W = cells[s];
        for (int x = 0; x < nc; x++) {
            uint32_t X = cells[x];
            if ((X & (X - 1)) == 0) continue;
            uint32_t sub[MAXN + 1]; int mn = 99, mx = -1;
            uint32_t t = X;
            while (t) { int v = __builtin_ctz(t); t &= t - 1; int c = __builtin_popcount(A[v] & W);
                if (c < mn) mn = c; if (c > mx) mx = c; }
            if (mn == mx) continue;
            for (int c = mn; c <= mx; c++) sub[c] = 0;
            t = X;
            while (t) { int v = __builtin_ctz(t); t &= t - 1; int c = __builtin_popcount(A[v] & W); sub[c] |= 1u << v; }
            int k = 0; for (int c = mn; c <= mx; c++) if (sub[c]) k++;
            for (int i = nc - 1; i > x; i--) cells[i + k - 1] = cells[i];
            int q = x; for (int c = mn; c <= mx; c++) if (sub[c]) cells[q++] = sub[c];
            nc += k - 1;
            goto restart;
        }
    }
    *pnc = nc;
}

static void canon_rec(const uint32_t *cells_in, int nc_in, int depth) {
    uint32_t cells[MAXN]; int nc = nc_in;
    memcpy(cells, cells_in, nc * sizeof(uint32_t));
    refine(cells, &nc);
    if (nc == N) {
        int p[MAXN], pos[MAXN];
        for (int i = 0; i < N; i++) { p[i] = __builtin_ctz(cells[i]); pos[p[i]] = i; }
        Key k; memset(&k, 0, sizeof k);
        for (int j = 1; j < N; j++) {
            uint32_t t = A[p[j]]; int base = j * (j - 1) / 2;
            while (t) { int u = __builtin_ctz(t); t &= t - 1; int i = pos[u];
                if (i < j) { int b = base + i; k.w[b >> 6] |= 1ULL << (b & 63); } }
        }
        int c = havebest ? keycmp(&k, &bestkey) : -1;
        if (c < 0) { bestkey = k; havebest = 1; memcpy(bestp, p, sizeof(int) * N); }
        else if (c == 0) { for (int i = 0; i < N; i++) { int a = uffind(bestp[i]), b = uffind(p[i]); if (a != b) uf[a] = b; } }
        return;
    }
    int tc = -1, ts = 99;
    for (int i = 0; i < nc; i++) { int s = __builtin_popcount(cells[i]); if (s > 1 && s < ts) { ts = s; tc = i; } }
    uint32_t X = cells[tc], tried = 0, t = X;
    uint32_t nxt[MAXN];
    while (t) {
        int v = __builtin_ctz(t); t &= t - 1;
        int skip = 0; uint32_t r = tried;
        while (r) { int u = __builtin_ctz(r); r &= r - 1;
            if ((A[u] & ~(1u << v)) == (A[v] & ~(1u << u))) { skip = 1; break; }   /* twins */
            if (depth == 0 && uffind(u) == uffind(v)) { skip = 1; break; }       /* same orbit (root) */
        }
        if (skip) continue;
        tried |= 1u << v;
        for (int i = 0; i < tc; i++) nxt[i] = cells[i];
        nxt[tc] = 1u << v; nxt[tc + 1] = X & ~(1u << v);
        for (int i = tc + 1; i < nc; i++) nxt[i + 1] = cells[i];
        canon_rec(nxt, nc + 1, depth + 1);
    }
}

static Key canon(void) {
    uint32_t cells[MAXN]; int nc = 0;
    /* initial ordered partition by degree */
    uint32_t bydeg[MAXN + 1]; memset(bydeg, 0, sizeof bydeg);
    for (int v = 0; v < N; v++) bydeg[__builtin_popcount(A[v])] |= 1u << v;
    for (int d = 0; d <= N; d++) if (bydeg[d]) cells[nc++] = bydeg[d];
    for (int v = 0; v < N; v++) uf[v] = v;
    havebest = 0;
    canon_rec(cells, nc, 0);
    return bestkey;
}

/* ---------- level storage ---------- */
typedef struct { Key *keys; size_t cnt, cap; uint32_t *tab; size_t tabsz; } Level;
static size_t maxgraphs = 30000000;   /* memory cap, env MAXG */
static void level_init(Level *L) { L->cnt = 0; L->cap = 1024; L->keys = malloc(L->cap * sizeof(Key));
    L->tabsz = 4096; L->tab = calloc(L->tabsz, sizeof(uint32_t)); }
static void level_free(Level *L) { free(L->keys); free(L->tab); }
static inline uint64_t khash(const Key *k) {
    uint64_t h = 0x9E3779B97F4A7C15ULL;
    for (int i = 0; i < KW; i++) { h ^= k->w[i]; h *= 0xC2B2AE3D27D4EB4FULL; h ^= h >> 29; }
    h *= 0xD6E8FEB86659FD93ULL; h ^= h >> 32;
    return h;
}
static int level_insert(Level *L, const Key *k) {
    if ((L->cnt + 1) * 2 > L->tabsz) {
        size_t ns = L->tabsz * 2; uint32_t *nt = calloc(ns, sizeof(uint32_t));
        if (!nt) { fprintf(stderr, "OOM\n"); exit(2); }
        for (size_t i = 0; i < L->cnt; i++) { size_t h = khash(&L->keys[i]) & (ns - 1);
            while (nt[h]) h = (h + 1) & (ns - 1); nt[h] = (uint32_t)(i + 1); }
        free(L->tab); L->tab = nt; L->tabsz = ns;
    }
    size_t h = khash(k) & (L->tabsz - 1);
    while (L->tab[h]) { if (keycmp(&L->keys[L->tab[h] - 1], k) == 0) return 0; h = (h + 1) & (L->tabsz - 1); }
    if (L->cnt >= maxgraphs) { printf("ABORT: more than %zu graphs in one level (memory cap); no result\n", maxgraphs); exit(3); }
    if (L->cnt == L->cap) { L->cap *= 2; L->keys = realloc(L->keys, L->cap * sizeof(Key));
        if (!L->keys) { fprintf(stderr, "OOM\n"); exit(2); } }
    L->keys[L->cnt] = *k; L->tab[h] = (uint32_t)(++L->cnt);
    return 1;
}
static void decode(const Key *k, int n) {
    for (int i = 0; i < n; i++) A[i] = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) { int b = j * (j - 1) / 2 + i;
        if (k->w[b >> 6] >> (b & 63) & 1) { A[i] |= 1u << j; A[j] |= 1u << i; } }
}

/* ---------- extension ---------- */
static uint32_t bad[MAXN];           /* forbidden pairs inside the new neighbourhood */
static uint32_t *big; static size_t nbig, capbig;  /* forbidden subsets of size >= 3 */
static Level *nextL; static int cur_j, cur_e;
static uint64_t final_count[MAXE + 40]; static int final_max = -1;
static uint64_t ext_tested, ext_ok;
static int stop_now = 0;

static void print_graph(int n, int e) {
    printf("WITNESS n=%d m=%d edges=%d :", n, M, e);
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (A[i] >> j & 1) printf(" %d-%d", i, j);
    printf("\n"); fflush(stdout);
}

/* class constraint F: every induced 7-core has <= CAP7 edges, every induced 8-core <= CAP8 edges.
   Checks all 7- and 8-subsets containing the new vertex j (child adjacency already in A). */
static int nocap = 0; static int CAP[9] = {0,0,0,999,999,999,999,9,11};   /* CAP[sz] = -1 forbids every core of order sz */ static FILE *dumpbad; static uint64_t cap_rej;
static int capviol(int j, uint32_t Nb) {
    if (__builtin_popcount(Nb) < 2) return 0;
    for (int sz = 3; sz <= 8; sz++) {
        if (j < sz - 1 || CAP[sz] >= 999) continue;
        uint32_t full = (1u << j) - 1;
        uint32_t T = (1u << (sz - 1)) - 1;
        while (T <= full) {
            if (__builtin_popcount(Nb & T) >= 2) {
                uint32_t S = T | (1u << j), t = S; int e = 0, ok = 1;
                while (t) { int v = __builtin_ctz(t); t &= t - 1; int c = __builtin_popcount(A[v] & S);
                    if (c < 2) { ok = 0; break; } e += c; }
                if (ok && e > 2 * CAP[sz]) return 1;
            }
            uint32_t c = T & -T, r = T + c; if (r < T) break;
            T = (((r ^ T) >> 2) / c) | r;
        }
    }
    return 0;
}
/* girth mode (env GIRTH=g): reject a child if the new vertex j lies on a cycle of length < g. */
static int girth_min = 0, printall = 0;
static int shortcycle(int j, uint32_t Nb) {
    uint32_t t = Nb;
    while (t) { int u = __builtin_ctz(t); t &= t - 1;
        uint32_t seen = (1u << u) | (1u << j), fr = 1u << u;
        for (int dep = 1; dep <= girth_min - 3; dep++) {   /* path u..w of length dep gives cycle length dep+2 */
            uint32_t nf = 0, f = fr; while (f) { int x = __builtin_ctz(f); f &= f - 1; nf |= A[x]; }
            nf &= ~seen; if (nf & Nb) return 1; seen |= nf; fr = nf; if (!fr) break;
        }
    }
    return 0;
}
static void emit(uint32_t Nb, int d) {
    for (size_t i = 0; i < nbig; i++) if ((big[i] & Nb) == big[i]) return;
    ext_ok++;
    int j = cur_j, e = cur_e + d;
    /* build child in A (temporarily) */
    uint32_t t = Nb; A[j] = Nb;
    while (t) { int u = __builtin_ctz(t); t &= t - 1; A[u] |= 1u << j; }
    if (girth_min && shortcycle(j, Nb)) {
        t = Nb; while (t) { int u = __builtin_ctz(t); t &= t - 1; A[u] &= ~(1u << j); }
        A[j] = 0; ext_ok--; return;
    }
    if (printall && j + 1 == n_target) { printf("FINAL %d", e); for (int a = 0; a <= j; a++) printf(" %x", A[a]); printf("\n"); }
    if (!nocap && capviol(j, Nb)) {
        if (dumpbad) { fprintf(dumpbad, "%d", j + 1); for (int a = 0; a <= j; a++) fprintf(dumpbad, " %x", A[a]); fprintf(dumpbad, "\n"); }
        t = Nb; while (t) { int u = __builtin_ctz(t); t &= t - 1; A[u] &= ~(1u << j); }
        A[j] = 0; ext_ok--; cap_rej++; return;
    }
    if (j + 1 == n_target) {
        if (final_count[e]++ == 0) print_graph(n_target, e);
        if (e > final_max) final_max = e;
        if (first_only) stop_now = 1;
    } else {
        N = j + 1; Key k = canon(); level_insert(nextL, &k);
    }
    t = Nb; while (t) { int u = __builtin_ctz(t); t &= t - 1; A[u] &= ~(1u << j); }
    A[j] = 0;
}

static void choose(uint32_t Nb, uint32_t cand, int r, int d) {
    if (stop_now) return;
    if (r == 0) { ext_tested++; emit(Nb, d); return; }
    if (__builtin_popcount(cand) < r) return;
    while (cand) {
        int u = __builtin_ctz(cand); cand &= cand - 1;
        choose(Nb | 1u << u, cand & ~bad[u], r - 1, d);
        if (__builtin_popcount(cand) < r) return;
    }
}

static int cmpu32(const void *a, const void *b) { uint32_t x = *(const uint32_t *)a, y = *(const uint32_t *)b; return x < y ? -1 : x > y; }

static void extend_parent(int j) {   /* parent in A on j vertices */
    int deg[MAXN], e = 0, dl = 99;
    for (int v = 0; v < j; v++) { deg[v] = __builtin_popcount(A[v]); e += deg[v]; if (deg[v] < dl) dl = deg[v]; }
    e /= 2; if (j == 0) dl = 0;
    cur_j = j; cur_e = e;
    int dmax = -1, dlist[MAXN], nd = 0;
    for (int d = 0; d <= dl + 1 && d <= j; d++) if (feas[j + 1][e + d][d]) { dlist[nd++] = d; dmax = d; }
    if (nd == 0) return;
    for (int v = 0; v < j; v++) bad[v] = 0;
    nbig = 0;
    if (j >= M - 1 && dmax >= 2) {
        uint32_t full = (j >= 32) ? 0xFFFFFFFFu : ((1u << j) - 1);
        uint32_t iso = 0; for (int v = 0; v < j; v++) if (deg[v] == 0) iso |= 1u << v;
        uint32_t S = (1u << (M - 1)) - 1;
        while (S <= full) {
            if (!(S & iso)) {
                uint32_t D = 0, t = S; int ok = 1;
                while (t) { int v = __builtin_ctz(t); t &= t - 1; int c = __builtin_popcount(A[v] & S);
                    if (c == 0) { ok = 0; break; } if (c == 1) D |= 1u << v; }
                if (ok) {
                    int nD = __builtin_popcount(D);
                    if (nD == 0) { t = S; while (t) { int v = __builtin_ctz(t); t &= t - 1; bad[v] |= S & ~(1u << v); } }
                    else if (nD == 1) { int u = __builtin_ctz(D); uint32_t R = S & ~D; bad[u] |= R;
                        t = R; while (t) { int v = __builtin_ctz(t); t &= t - 1; bad[v] |= D; } }
                    else if (nD == 2) { int u = __builtin_ctz(D); int w = __builtin_ctz(D & (D - 1)); bad[u] |= 1u << w; bad[w] |= 1u << u; }
                    else if (nD <= dmax) {
                        if (nbig == capbig) { capbig = capbig ? capbig * 2 : 4096; big = realloc(big, capbig * sizeof(uint32_t)); }
                        big[nbig++] = D;
                    }
                }
            }
            uint32_t c = S & -S, r = S + c; if (r < S) break;   /* Gosper */
            S = (((r ^ S) >> 2) / c) | r;
        }
        if (nbig > 1) { qsort(big, nbig, sizeof(uint32_t), cmpu32); size_t q = 1;
            for (size_t i = 1; i < nbig; i++) if (big[i] != big[q - 1]) big[q++] = big[i]; nbig = q; }
    }
    for (int x = 0; x < nd && !stop_now; x++) {
        int d = dlist[x];
        uint32_t must = 0, allowed = 0;
        int okd = 1;
        for (int v = 0; v < j; v++) {
            if (deg[v] < d - 1) { okd = 0; break; }
            if (deg[v] == d - 1) must |= 1u << v; else allowed |= 1u << v;
        }
        if (!okd) continue;
        int nm = __builtin_popcount(must);
        if (nm > d) continue;
        uint32_t t = must; int okm = 1;
        while (t) { int u = __builtin_ctz(t); t &= t - 1; if (bad[u] & must) { okm = 0; break; } allowed &= ~bad[u]; }
        if (!okm) continue;
        choose(must, allowed, d - nm, d);
    }
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: exact n m E U_1..U_{n-1} [first]\n"); return 1; }
    n_target = atoi(argv[1]); M = atoi(argv[2]); E_target = atoi(argv[3]);
    if (n_target > 32 || n_target * (n_target - 1) / 2 > 64 * KW + n_target - 1 || n_target < 2 || M < 3) { fprintf(stderr, "bad n/m\n"); return 1; }
    for (int j = 1; j < n_target; j++) {
        if (3 + j >= argc) { fprintf(stderr, "need U_1..U_{n-1}\n"); return 1; }
        U[j] = atoi(argv[3 + j]); int c = j * (j - 1) / 2; if (U[j] > c) U[j] = c;
    }
    if (argc > 3 + n_target && !strcmp(argv[3 + n_target], "first")) first_only = 1;
    printf("# exact n=%d m=%d E>=%d ; assumed upper bounds U_j (j=1..%d):", n_target, M, E_target, n_target - 1);
    for (int j = 1; j < n_target; j++) printf(" %d", U[j]);
    printf("\n");
    /* feasibility table */
    int n = n_target;
    for (int e = E_target; e <= MAXE + 39; e++) for (int d = 0; d <= n - 1; d++) if (d * n <= 2 * e) feas[n][e][d] = 1;
    for (int j = n - 1; j >= 1; j--)
        for (int e = 0; e <= U[j]; e++) for (int dl = 0; dl <= j - 1; dl++) {
            if (dl * j > 2 * e) continue;
            int ok = 0;
            for (int d = 0; d <= dl + 1 && d <= j; d++) if (feas[j + 1][e + d][d]) { ok = 1; break; }
            feas[j][e][dl] = ok;
        }
    for (int j = 1; j <= n; j++) {
        int lo = -1, hi = -1;
        for (int e = 0; e <= MAXE; e++) { int any = 0; for (int d = 0; d < j; d++) any |= feas[j][e][d]; if (j == 1) any = feas[1][e][0];
            if (any) { if (lo < 0) lo = e; hi = e; } }
        printf("# level %d feasible edge window [%d,%d]\n", j, lo, j == n ? -1 : hi);
    }
    if (getenv("MAXG")) maxgraphs = (size_t)atoll(getenv("MAXG"));
    if (getenv("NOCAP")) nocap = 1;
    if (getenv("GIRTH")) girth_min = atoi(getenv("GIRTH"));
    if (getenv("PRINTALL")) printall = 1;
    for (int sz = 3; sz <= 8; sz++) { char nm[8]; snprintf(nm, 8, "CAP%d", sz); if (getenv(nm)) CAP[sz] = atoi(getenv(nm)); }
    printf("# caps 3..8: %d %d %d %d %d %d\n", CAP[3], CAP[4], CAP[5], CAP[6], CAP[7], CAP[8]);
    if (getenv("DUMPBAD")) dumpbad = fopen(getenv("DUMPBAD"), "w");
    printf("# class constraint: nocap=%d CAP7=%d CAP8=%d\n", nocap, CAP[7], CAP[8]);
    clock_t t0 = clock();
    FILE *dumpf = getenv("DUMP") ? fopen(getenv("DUMP"), "w") : NULL;  /* optional: dump every stored graph (level, key words) */
    Level cur, nxt; level_init(&cur);
    if (!feas[1][0][0]) { printf("RESULT n=%d m=%d E=%d : NONE (level 1 infeasible)\n", n, M, E_target); return 0; }
    Key k0; memset(&k0, 0, sizeof k0); level_insert(&cur, &k0);
    for (int j = 1; j < n && !stop_now; j++) {
        level_init(&nxt); nextL = &nxt; ext_tested = ext_ok = 0;
        for (size_t i = 0; i < cur.cnt && !stop_now; i++) { decode(&cur.keys[i], j); extend_parent(j); }
        printf("# level %d -> %d : parents=%zu candidates=%llu Ffree=%llu", j, j + 1, cur.cnt,
               (unsigned long long)ext_tested, (unsigned long long)ext_ok);
        if (j + 1 < n) {
            printf(" distinct=%zu ; by edges:", nxt.cnt);
            uint64_t hist[MAXE + 1]; memset(hist, 0, sizeof hist);
            for (size_t i = 0; i < nxt.cnt; i++) { int pc = 0; for (int q = 0; q < KW; q++) pc += __builtin_popcountll(nxt.keys[i].w[q]); hist[pc]++; }
            for (int e = 0; e <= MAXE; e++) if (hist[e]) printf(" %d:%llu", e, (unsigned long long)hist[e]);
        }
        printf(" ; t=%.1fs\n", (double)(clock() - t0) / CLOCKS_PER_SEC); fflush(stdout);
        if (dumpf && j + 1 < n) for (size_t i = 0; i < nxt.cnt; i++)
            fprintf(dumpf, "%d %llx %llx %llx\n", j + 1, (unsigned long long)nxt.keys[i].w[0], (unsigned long long)nxt.keys[i].w[1], (unsigned long long)nxt.keys[i].w[2]);
        level_free(&cur); cur = nxt;
    }
    if (final_max < 0) printf("RESULT n=%d m=%d E=%d : NONE (no F_m-free graph on %d vertices with >= %d edges)\n", n, M, E_target, n, E_target);
    else { printf("RESULT n=%d m=%d E=%d : FOUND max_edges=%d%s ; labelled-extension counts:", n, M, E_target, final_max, first_only ? " (first only, not exhaustive)" : "");
        for (int e = 0; e <= MAXE; e++) if (final_count[e]) printf(" %d:%llu", e, (unsigned long long)final_count[e]);
        printf("\n"); }
    if (dumpf) fclose(dumpf);
    printf("# total time %.1fs\n", (double)(clock() - t0) / CLOCKS_PER_SEC);
    return 0;
}
