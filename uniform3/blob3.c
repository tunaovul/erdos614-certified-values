/* blob3.c -- two-blob profile/demand check for Erdos #614 (re-implementation of uniform2/blob.c; 64-bit
 * profiles, all sizes r = 2..m-2, complement input, edge-range filters, text tables with representatives).
 * Definitions (uniform_2.md section 2).  H = S u U, delta(H[S]) >= 2, every u in U has <= 1 neighbour in S,
 * T = set of attached u.  Bit (r,a) = 3*(r-2)+a, 2 <= r <= m-2, a in {0,1,2}.
 *  profile(S): (r,0) some r-set W of S has min degree >= 2;
 *              (r,1) for EVERY s there is an r-set W containing s whose only possible vertex of W-degree < 2 is s, with W-degree(s) >= 1;
 *              (r,2) for EVERY pair s1,s2 (s1 = s2 allowed) there is an r-set W containing both such that every
 *                    w in W has deg_W(w) + [w = s1] + [w = s2] >= 2.
 *  demand(U,T): (r,a) some X in U, |X| = m-r, no vertex of X-degree 0, the vertices of X-degree 1 all lie in T
 *              and there are exactly a <= 2 of them.
 * Lemma 10: H F_m-free  ==>  profile(S) & demand(U,T) = 0.
 *   blob3 S m ns comp ranges out < dump : table profile -> max e(S), over graphs with delta >= 2, e in ranges
 *   blob3 U m nu comp flag ranges out < dump : table demand -> max e(U)+|T| over (U,T), e(U) in ranges;
 *        flag 0: no condition; 1: deg_U(u)+[u in T] >= 2 for all u; 2: delta(U) >= 2;
 *        3: delta(U) >= 2 and deg_U(u)+[u in T] >= 3
 *   blob3 C target Sfile.. -- Ufile.. : max e(S)+e(U)+|T| over pairs with profile & demand = 0
 * comp = 1: every input graph is complemented first.  dump lines "n w0 w1 w2" (hex), bit j(j-1)/2+i <-> edge {i,j}. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64; typedef uint32_t u32;
#define PC __builtin_popcount
static int n; static u32 A[16];
typedef struct { u64 key; int val; u64 w0, w1; u32 T; int used; } Ent;
static Ent *tab; static size_t cap = 1 << 16, cnt = 0;
static size_t hsh(u64 k) { k ^= k >> 31; k *= 0x9E3779B97F4A7C15ull; k ^= k >> 29; return (size_t)k; }
static void put(u64 key, int val, u64 w0, u64 w1, u32 T);
static void grow(void) { Ent *o = tab; size_t oc = cap; cap *= 2; tab = calloc(cap, sizeof(Ent)); cnt = 0;
    for (size_t i = 0; i < oc; i++) if (o[i].used) put(o[i].key, o[i].val, o[i].w0, o[i].w1, o[i].T); free(o); }
static void put(u64 key, int val, u64 w0, u64 w1, u32 T) {
    size_t i = hsh(key) & (cap - 1);
    while (tab[i].used && tab[i].key != key) i = (i + 1) & (cap - 1);
    if (!tab[i].used) { tab[i].used = 1; tab[i].key = key; tab[i].val = val; tab[i].w0 = w0; tab[i].w1 = w1; tab[i].T = T; if (++cnt * 2 > cap) grow(); }
    else if (val > tab[i].val) { tab[i].val = val; tab[i].w0 = w0; tab[i].w1 = w1; tab[i].T = T; }
}
static int inrange(const char *r, int e) { /* "a-b,c-d" */
    const char *p = r; while (*p) { int a, b, k; if (sscanf(p, "%d-%d%n", &a, &b, &k) != 2) { fprintf(stderr, "bad range\n"); exit(2); }
        if (e >= a && e <= b) return 1; p += k; if (*p == ',') p++; } return 0; }
static int dec(u64 w0, u64 w1, int comp) { int e = 0; for (int i = 0; i < n; i++) A[i] = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) { int b = j * (j - 1) / 2 + i; int x = b < 64 ? (int)(w0 >> b & 1) : (int)(w1 >> (b - 64) & 1);
        if (x ^ comp) { A[i] |= 1u << j; A[j] |= 1u << i; e++; } } return e; }
typedef struct { u64 key; int val; u64 w0, w1; u32 T; } Row;
static Row *load(char **files, int nf, size_t *np) { tab = calloc(cap, sizeof(Ent));
    for (int f = 0; f < nf; f++) { FILE *fp = fopen(files[f], "r"); if (!fp) { fprintf(stderr, "cannot open %s\n", files[f]); exit(2); }
        unsigned long long k, w0, w1; int v; unsigned T; while (fscanf(fp, "%llx %d %llx %llx %x", &k, &v, &w0, &w1, &T) == 5) put(k, v, w0, w1, T); fclose(fp); }
    Row *r = malloc((cnt + 1) * sizeof(Row)); size_t q = 0;
    for (size_t i = 0; i < cap; i++) if (tab[i].used) { r[q].key = tab[i].key; r[q].val = tab[i].val; r[q].w0 = tab[i].w0; r[q].w1 = tab[i].w1; r[q].T = tab[i].T; q++; }
    free(tab); cap = 1 << 16; cnt = 0; *np = q; return r; }
static int rowcmp(const void *a, const void *b) { const Row *x = a, *y = b; if (x->val != y->val) return y->val - x->val; return x->key < y->key ? -1 : x->key > y->key; }
int main(int argc, char **argv) {
    char mode = argv[1][0];
    if (mode == 'C') {
        int target = atoi(argv[2]); int sep = 3; while (sep < argc && strcmp(argv[sep], "--")) sep++;
        size_t ns, nu; Row *S = load(argv + 3, sep - 3, &ns); Row *U = load(argv + sep + 1, argc - sep - 1, &nu);
        qsort(S, ns, sizeof(Row), rowcmp); qsort(U, nu, sizeof(Row), rowcmp);
        int best = -1; long reach = 0; size_t bi = 0, bj = 0;
        for (size_t i = 0; i < ns; i++) for (size_t j = 0; j < nu; j++) { int tot = S[i].val + U[j].val;
            if (tot < target && tot <= best) break;
            if (S[i].key & U[j].key) continue;
            if (tot > best) { best = tot; bi = i; bj = j; }
            if (tot >= target) { reach++; if (reach <= 20) printf("REACH prof=%llx eS=%d S=%llx,%llx dem=%llx val=%d U=%llx,%llx T=%x\n", (unsigned long long)S[i].key, S[i].val, (unsigned long long)S[i].w0, (unsigned long long)S[i].w1, (unsigned long long)U[j].key, U[j].val, (unsigned long long)U[j].w0, (unsigned long long)U[j].w1, U[j].T); } }
        if (best >= 0) printf("ARGMAX prof=%llx eS=%d S=%llx,%llx dem=%llx val=%d U=%llx,%llx T=%x\n", (unsigned long long)S[bi].key, S[bi].val, (unsigned long long)S[bi].w0, (unsigned long long)S[bi].w1, (unsigned long long)U[bj].key, U[bj].val, (unsigned long long)U[bj].w0, (unsigned long long)U[bj].w1, U[bj].T);
        printf("RESULT profiles=%zu demands=%zu max total e(S)+e(U)+|T| over compatible pairs = %d ; target %d ; pairs reaching target: %ld\n", ns, nu, best, target, reach);
        return 0;
    }
    int m = atoi(argv[2]); n = atoi(argv[3]); int comp = atoi(argv[4]); int flag = 0; const char *rng, *out;
    if (mode == 'U') { flag = atoi(argv[5]); rng = argv[6]; out = argv[7]; } else { rng = argv[5]; out = argv[6]; }
    if (n > 16 || m - 2 > 22) { fprintf(stderr, "too large\n"); return 2; }
    tab = calloc(cap, sizeof(Ent));
    char line[256]; long ng = 0, nread = 0; u32 full = (1u << n) - 1;
    u64 *DT = malloc(sizeof(u64) << n);
    while (fgets(line, sizeof line, stdin)) {
        int lev; unsigned long long w0, w1; if (sscanf(line, "%d %llx %llx", &lev, &w0, &w1) != 3 || lev != n) continue;
        nread++; int e = dec(w0, w1, comp); if (!inrange(rng, e)) continue;
        int mind = 99; for (int v = 0; v < n; v++) if (PC(A[v]) < mind) mind = PC(A[v]);
        if (mode == 'S') {
            if (mind < 2) continue; ng++;
            u32 c0 = 0, c1[24], c2[24][16]; memset(c1, 0, sizeof c1); memset(c2, 0, sizeof c2);
            for (u32 W = 3; W <= full; W++) { int r = PC(W); if (r < 2 || r > m - 2) continue;
                int nd = 0, def[3], dd[3]; u32 t = W;
                while (t) { int v = __builtin_ctz(t); t &= t - 1; int d = PC(A[v] & W); if (d < 2) { if (nd == 2) { nd = 3; break; } def[nd] = v; dd[nd] = d; nd++; } }
                if (nd == 3) continue;
                if (nd == 0) { c0 |= 1u << r; c1[r] |= W; t = W; while (t) { int v = __builtin_ctz(t); t &= t - 1; c2[r][v] |= W; } }
                else if (nd == 1) { int s = def[0];
                    if (dd[0] == 1) { c1[r] |= 1u << s; c2[r][s] |= W; t = W; while (t) { int v = __builtin_ctz(t); t &= t - 1; c2[r][v] |= 1u << s; } }
                    else c2[r][s] |= 1u << s; }
                else if (dd[0] == 1 && dd[1] == 1) { c2[r][def[0]] |= 1u << def[1]; c2[r][def[1]] |= 1u << def[0]; }
            }
            u64 prof = 0;
            for (int r = 2; r <= m - 2 && r <= n; r++) { int b = (r - 2) * 3;
                if (c0 >> r & 1) prof |= 1ull << b; if (c1[r] == full) prof |= 1ull << (b + 1);
                int all = 1; for (int v = 0; v < n; v++) if (c2[r][v] != full) all = 0; if (all) prof |= 1ull << (b + 2); }
            put(prof, e, w0, w1, comp);
        } else {
            if (flag >= 1 && mind < 1) continue; if (flag >= 2 && mind < 2) continue; ng++;
            u64 D0 = 0, D1[16], D2[16][16]; memset(D1, 0, sizeof D1); memset(D2, 0, sizeof D2);
            for (u32 X = 3; X <= full; X++) { int j = PC(X), r = m - j; if (j < 2 || r < 2) continue;
                int a = 0, e1[3], ok = 1; u32 t = X;
                while (t) { int v = __builtin_ctz(t); t &= t - 1; int d = PC(A[v] & X); if (d == 0) { ok = 0; break; } if (d == 1) { if (a == 2) { ok = 0; break; } e1[a++] = v; } }
                if (!ok) continue; u64 bit = 1ull << ((r - 2) * 3 + a);
                if (a == 0) D0 |= bit; else if (a == 1) D1[e1[0]] |= bit; else { D2[e1[0]][e1[1]] |= bit; D2[e1[1]][e1[0]] |= bit; } }
            u32 need = 0; int lim = flag == 3 ? 3 : 2; if (flag == 1 || flag == 3) for (int v = 0; v < n; v++) if (PC(A[v]) < lim) need |= 1u << v;
            DT[0] = D0; if (!need) put(D0, e, w0, w1, 0);
            for (u32 T = 1; T <= full; T++) { int v = __builtin_ctz(T); u32 Tp = T & (T - 1); u64 D = DT[Tp] | D1[v]; u32 t = Tp;
                while (t) { int w = __builtin_ctz(t); t &= t - 1; D |= D2[v][w]; } DT[T] = D;
                if (need & ~T) continue; put(D, e + PC(T), w0, w1, T); }
        }
    }
    FILE *f = fopen(out, "w"); for (size_t i = 0; i < cap; i++) if (tab[i].used) fprintf(f, "%llx %d %llx %llx %x\n", (unsigned long long)tab[i].key, tab[i].val, (unsigned long long)tab[i].w0, (unsigned long long)tab[i].w1, tab[i].T); fclose(f);
    printf("mode %c m=%d n=%d comp=%d flag=%d ranges=%s: lines read %ld, graphs used %ld, distinct keys %zu\n", mode, m, n, comp, flag, rng, nread, ng, cnt);
    return 0;
}
