// Independent exhaustive solver for ex*(n,m) (Erdos #614), check2.
// Method: isomorph-free DFS by canonical augmentation (McKay-style canonical parent test),
// no stored levels.  See ../../../../context/Erdos614/attempts/exact_check2.md for soundness.
// usage: gen n m E U_1 ... U_{n-1} [mode [mod res splitlevel]]
//   mode 0: decide max edges among F_m-free graphs on n vertices with >= E edges
//   mode 1: list all classes at level n (use E=0, U_j=C(j,2)); prints classes and labelled counts per e
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXN 20
typedef uint32_t u32;
typedef struct { u32 r[MAXN]; } Key;
static int NN, MM, EE, MODE, U[MAXN + 2];
static int SPLITMOD = 1, SPLITRES = 0, SPLITLEV = -1; static long splitctr = 0;
static int PARANOID = 0;
#define BIT(x) ((u32)1 << (x))
#define PC(x) __builtin_popcount(x)

/* ---------------- canonical form ---------------- */
static int cn; static const u32 *cadj;
static u32 first_rows[MAXN], best_rows[MAXN]; static int first_at[MAXN];
static int first_path[MAXN], first_plen, have_first, cpath[MAXN];
static int orb[MAXN + 1][MAXN];
static long canon_calls = 0, canon_leaves = 0;
static int ofind(int *p, int x) { while (p[x] != x) { p[x] = p[p[x]]; x = p[x]; } return x; }
static void ounion(int *p, int a, int b) { a = ofind(p, a); b = ofind(p, b); if (a != b) { if (a < b) p[b] = a; else p[a] = b; } }

static void refine(int *col) {
    int n = cn; static signed char sig[MAXN][MAXN + 1];
    for (;;) {
        for (int v = 0; v < n; v++) {
            memset(sig[v], 0, n + 1); sig[v][0] = (signed char)col[v];
            u32 a = cadj[v]; while (a) { int w = __builtin_ctz(a); a &= a - 1; sig[v][1 + col[w]]++; }
        }
        int idx[MAXN];
        for (int i = 0; i < n; i++) {
            int v = i, k = i;
            while (k > 0 && memcmp(sig[idx[k - 1]], sig[v], n + 1) > 0) { idx[k] = idx[k - 1]; k--; }
            idx[k] = v;
        }
        int changed = 0, c = 0;
        for (int i = 0; i < n; i++) {
            if (i > 0 && memcmp(sig[idx[i - 1]], sig[idx[i]], n + 1) != 0) c = i;
            if (col[idx[i]] != c) { changed = 1; }
        }
        if (!changed) return;
        c = 0; int nc[MAXN];
        for (int i = 0; i < n; i++) {
            if (i > 0 && memcmp(sig[idx[i - 1]], sig[idx[i]], n + 1) != 0) c = i;
            nc[idx[i]] = c;
        }
        memcpy(col, nc, n * sizeof(int));
    }
}
#define NOJ 1000
static int csearch(int depth, int *col) {
    int n = cn;
    refine(col);
    int cnt[MAXN]; memset(cnt, 0, sizeof cnt);
    for (int v = 0; v < n; v++) cnt[col[v]]++;
    int tc = -1; for (int c = 0; c < n; c++) if (cnt[c] >= 2) { tc = c; break; }
    if (tc < 0) {
        canon_leaves++;
        int at[MAXN]; u32 rows[MAXN];
        for (int v = 0; v < n; v++) at[col[v]] = v;
        for (int i = 0; i < n; i++) { u32 a = cadj[at[i]], r = 0; while (a) { int w = __builtin_ctz(a); a &= a - 1; r |= BIT(col[w]); } rows[i] = r; }
        if (!have_first) {
            have_first = 1; memcpy(first_rows, rows, n * sizeof(u32)); memcpy(best_rows, rows, n * sizeof(u32));
            memcpy(first_at, at, n * sizeof(int)); first_plen = depth; memcpy(first_path, cpath, depth * sizeof(int));
            return NOJ;
        }
        if (memcmp(rows, first_rows, n * sizeof(u32)) == 0) {
            int a = 0; while (a < depth && a < first_plen && cpath[a] == first_path[a]) a++;
            if (a >= depth) return NOJ;
            for (int t = 0; t <= a; t++) for (int i = 0; i < n; i++) ounion(orb[t], first_at[i], at[i]);
            return a;
        }
        int less = 0;
        for (int i = 0; i < n; i++) if (rows[i] != best_rows[i]) { less = rows[i] < best_rows[i]; break; }
        if (less) memcpy(best_rows, rows, n * sizeof(u32));
        return NOJ;
    }
    for (int x = 0; x < n; x++) orb[depth][x] = x;
    int tried[MAXN], nt = 0;
    for (int u = 0; u < n; u++) if (col[u] == tc) {
        int skip = 0;
        for (int i = 0; i < nt && !skip; i++) {
            int w = tried[i];
            if (((cadj[u] ^ cadj[w]) & ~(BIT(u) | BIT(w))) == 0) skip = 1;
            else if (ofind(orb[depth], u) == ofind(orb[depth], w)) skip = 1;
        }
        if (skip) continue;
        int nc[MAXN]; memcpy(nc, col, n * sizeof(int));
        for (int x = 0; x < n; x++) if (col[x] == tc && x != u) nc[x] = tc + 1;
        cpath[depth] = u;
        int r = csearch(depth + 1, nc);
        tried[nt++] = u;
        if (r < depth) return r;
    }
    return NOJ;
}
static void canon(const u32 *adj, int n, Key *out) {
    canon_calls++;
    cn = n; cadj = adj; have_first = 0;
    int col[MAXN]; memset(col, 0, sizeof col);
    csearch(0, col);
    memset(out, 0, sizeof *out); memcpy(out->r, best_rows, n * sizeof(u32));
}
static int keycmp(const Key *a, const Key *b) {
    for (int i = 0; i < MAXN; i++) if (a->r[i] != b->r[i]) return a->r[i] < b->r[i] ? -1 : 1;
    return 0;
}
static void delvertex(const u32 *adj, int n, int u, u32 *out) { /* vertex n-1 takes label u */
    int last = n - 1;
    for (int v = 0; v < n; v++) {
        if (v == u) continue;
        u32 a = adj[v] & ~BIT(u);
        if (u != last && (a & BIT(last))) { a &= ~BIT(last); a |= BIT(u); }
        out[(v == last) ? u : v] = a;
    }
    if (u == last) return;
}
static void permute_graph(const u32 *adj, int n, u32 *out) {
    int p[MAXN]; for (int i = 0; i < n; i++) p[i] = i;
    for (int i = n - 1; i > 0; i--) { int k = rand() % (i + 1); int t = p[i]; p[i] = p[k]; p[k] = t; }
    for (int v = 0; v < n; v++) { u32 a = adj[v], r = 0; while (a) { int w = __builtin_ctz(a); a &= a - 1; r |= BIT(p[w]); } out[p[v]] = r; }
}

/* ---------------- feasibility table ---------------- */
static char reach[MAXN + 2][192][MAXN + 2];
static void build_reach(void) {
    int n = NN;
    for (int e = 0; e <= 190; e++) for (int d = 0; d <= n; d++) reach[n][e][d] = (e >= EE && d * n <= 2 * e);
    for (int j = n - 1; j >= 1; j--)
        for (int e = 0; e <= 190; e++) for (int dl = 0; dl <= j; dl++) {
            char ok = 0;
            if (e <= U[j] && dl * j <= 2 * e)
                for (int d = 0; d <= dl + 1 && d <= j; d++) if (e + d <= 190 && reach[j + 1][e + d][d]) { ok = 1; break; }
            reach[j][e][dl] = ok;
        }
}

/* ---------------- generation ---------------- */
typedef struct { u32 adj[MAXN]; Key key; } Child;
static int childcmp(const void *a, const void *b) { return keycmp(&((const Child *)a)->key, &((const Child *)b)->key); }
static int u32cmp(const void *a, const void *b) { u32 x = *(const u32 *)a, y = *(const u32 *)b; return x < y ? -1 : x > y; }
static long nodes[MAXN + 2], cand[MAXN + 2];
static int maxe = -1; static u32 wit[MAXN];
static long cls[192]; static double lab[192];

/* forbidden structure of current parent */
static u32 fp[MAXN]; static u32 *big = NULL; static int nbig = 0, capbig = 0;
static void build_forbidden(const u32 *adj, int j, int dmax) {
    memset(fp, 0, sizeof fp); nbig = 0;
    int k = MM - 1; if (k > j || dmax < 2) return;
    u32 lim = BIT(j), S = BIT(k) - 1;
    while (S < lim) {
        u32 D = 0, t = S; int bad = 0;
        while (t) { int v = __builtin_ctz(t); t &= t - 1; int c = PC(adj[v] & S); if (c == 0) { bad = 1; break; } if (c == 1) D |= BIT(v); }
        if (!bad) {
            int nd = PC(D);
            if (nd == 0) { t = S; while (t) { int v = __builtin_ctz(t); t &= t - 1; fp[v] |= S & ~BIT(v); } }
            else if (nd == 1) { int u = __builtin_ctz(D); fp[u] |= S & ~D; t = S & ~D; while (t) { int v = __builtin_ctz(t); t &= t - 1; fp[v] |= D; } }
            else if (nd == 2) { int a = __builtin_ctz(D); int b = __builtin_ctz(D & (D - 1)); fp[a] |= BIT(b); fp[b] |= BIT(a); }
            else if (nd <= dmax) { if (nbig == capbig) { capbig = capbig ? 2 * capbig : 1024; big = realloc(big, capbig * sizeof(u32)); } big[nbig++] = D; }
        }
        u32 c = S & -S, r = S + c; S = (((r ^ S) >> 2) / c) | r;
    }
    if (nbig > 1) { qsort(big, nbig, sizeof(u32), u32cmp); int w = 1; for (int i = 1; i < nbig; i++) if (big[i] != big[w - 1]) big[w++] = big[i]; nbig = w; }
}
static u32 *Ns = NULL; static int nNs = 0, capNs = 0;
static void enumN(u32 cur, u32 allowed, int need) {
    if (need == 0) {
        for (int i = 0; i < nbig; i++) if ((big[i] & ~cur) == 0) return;
        if (nNs == capNs) { capNs = capNs ? 2 * capNs : 4096; Ns = realloc(Ns, capNs * sizeof(u32)); }
        Ns[nNs++] = cur; return;
    }
    if (PC(allowed) < need) return;
    while (allowed) {
        int v = __builtin_ctz(allowed); allowed &= allowed - 1;
        enumN(cur | BIT(v), allowed & ~fp[v], need - 1);
    }
}
static long vkey(const u32 *adj, const int *deg, int u) {
    long s = 0; int tri = 0; u32 a = adj[u];
    while (a) { int w = __builtin_ctz(a); a &= a - 1; s += deg[w] * deg[w]; tri += PC(adj[w] & adj[u]); }
    return s * 1024 + tri;
}
/* canonical-parent test: is deleting v (=n-1) the canonical deletion of C? pkey = canon(C - v) */
static int accept(const u32 *adj, int n, const Key *pkey) {
    int deg[MAXN], v = n - 1; for (int i = 0; i < n; i++) deg[i] = PC(adj[i]);
    int d = deg[v]; long kv = vkey(adj, deg, v);
    int tie[MAXN], nt = 0;
    for (int u = 0; u < v; u++) if (deg[u] == d) {
        long ku = vkey(adj, deg, u);
        if (ku > kv) return 0;
        if (ku == kv && ((adj[u] ^ adj[v]) & ~(BIT(u) | BIT(v))) != 0) tie[nt++] = u;
    }
    for (int i = 0; i < nt; i++) {
        u32 sub[MAXN]; Key k; delvertex(adj, n, tie[i], sub); canon(sub, n - 1, &k);
        if (keycmp(&k, pkey) < 0) return 0;
    }
    return 1;
}
static double autcount(const u32 *adj, int n, int pos, int *img, u32 used) {
    if (pos == n) return 1;
    double s = 0;
    for (int x = 0; x < n; x++) if (!(used & BIT(x)) && PC(adj[x]) == PC(adj[pos])) {
        int ok = 1;
        for (int q = 0; q < pos && ok; q++) if (((adj[pos] >> q) & 1) != ((adj[x] >> img[q]) & 1)) ok = 0;
        if (ok) { img[pos] = x; s += autcount(adj, n, pos + 1, img, used | BIT(x)); }
    }
    return s;
}
static void dfs(int j, const u32 *adj, int e, const Key *pkey) {
    nodes[j]++;
    if (j == NN) {
        cls[e]++; int img[MAXN]; double f = 1; for (int i = 2; i <= NN; i++) f *= i;
        lab[e] += f / autcount(adj, NN, 0, img, 0);
        if (e > maxe) { maxe = e; memcpy(wit, adj, sizeof wit); }
        return;
    }
    if (j == SPLITLEV) { if ((splitctr++) % SPLITMOD != SPLITRES) return; }
    int deg[MAXN], dl = MAXN; for (int i = 0; i < j; i++) { deg[i] = PC(adj[i]); if (deg[i] < dl) dl = deg[i]; }
    int dmax = -1;
    for (int d = 0; d <= dl + 1 && d <= j; d++) if (reach[j + 1][e + d][d]) dmax = d;
    if (dmax < 0) return;
    build_forbidden(adj, j, dmax);
    int last = (j + 1 == NN && MODE == 0);
    Child *ch = NULL; int nch = 0, capch = 0;
    u32 all = BIT(j) - 1;
    for (int d = dmax; d >= 0; d--) {
        if (!reach[j + 1][e + d][d]) continue;
        if (last && e + d <= maxe) continue;
        u32 forced = 0; for (int i = 0; i < j; i++) if (deg[i] == d - 1) forced |= BIT(i);
        if (PC(forced) > d) continue;
        u32 allowed = all & ~forced; int bad = 0; u32 t = forced;
        while (t) { int u = __builtin_ctz(t); t &= t - 1; if (fp[u] & forced) bad = 1; allowed &= ~fp[u]; }
        if (bad) continue;
        nNs = 0; enumN(forced, allowed, d - PC(forced));
        /* enumN writes into global Ns; copy since recursion below is deferred (children processed after) */
        cand[j + 1] += nNs;
        for (int i = 0; i < nNs; i++) {
            u32 C[MAXN]; memset(C, 0, sizeof C); memcpy(C, adj, j * sizeof(u32));
            u32 Nn = Ns[i]; C[j] = Nn; t = Nn; while (t) { int u = __builtin_ctz(t); t &= t - 1; C[u] |= BIT(j); }
            if (last) { if (e + d > maxe) { maxe = e + d; memcpy(wit, C, sizeof wit); } break; }
            if (!accept(C, j + 1, pkey)) continue;
            if (nch == capch) { capch = capch ? 2 * capch : 64; ch = realloc(ch, capch * sizeof(Child)); }
            memcpy(ch[nch].adj, C, sizeof C); canon(C, j + 1, &ch[nch].key);
            if (PARANOID) { u32 Q[MAXN]; Key k2; permute_graph(C, j + 1, Q); canon(Q, j + 1, &k2); if (keycmp(&k2, &ch[nch].key)) { fprintf(stderr, "CANON MISMATCH\n"); exit(3); } }
            nch++;
        }
    }
    if (nch) {
        qsort(ch, nch, sizeof(Child), childcmp);
        for (int i = 0; i < nch; i++) {
            if (i > 0 && keycmp(&ch[i].key, &ch[i - 1].key) == 0) continue;
            dfs(j + 1, ch[i].adj, e + PC(ch[i].adj[j]), &ch[i].key);
        }
    }
    free(ch);
}
int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage\n"); return 2; }
    NN = atoi(argv[1]); MM = atoi(argv[2]); EE = atoi(argv[3]);
    if (NN > MAXN || argc < 3 + NN) { fprintf(stderr, "bad args\n"); return 2; }
    for (int j = 1; j < NN; j++) U[j] = atoi(argv[3 + j]);
    U[NN] = NN * (NN - 1) / 2;
    int a = 3 + NN;
    if (argc > a) MODE = atoi(argv[a]);
    if (argc > a + 3) { SPLITMOD = atoi(argv[a + 1]); SPLITRES = atoi(argv[a + 2]); SPLITLEV = atoi(argv[a + 3]); }
    if (getenv("PARANOID")) PARANOID = 1;
    srand(12345);
    build_reach();
    printf("RUN n=%d m=%d E=%d mode=%d U=", NN, MM, EE, MODE); for (int j = 1; j < NN; j++) printf("%d ", U[j]); printf("split=%d/%d@%d paranoid=%d\n", SPLITRES, SPLITMOD, SPLITLEV, PARANOID);
    u32 adj[MAXN]; memset(adj, 0, sizeof adj); Key k; memset(&k, 0, sizeof k);
    if (NN == 1) { printf("RESULT max_edges=0\n"); return 0; }
    if (reach[1][0][0]) dfs(1, adj, 0, &k);
    for (int j = 1; j <= NN; j++) printf("level %d nodes %ld cand %ld\n", j, nodes[j], cand[j]);
    printf("canon_calls %ld leaves %ld\n", canon_calls, canon_leaves);
    if (MODE == 1) { long tot = 0; for (int e = 0; e <= 190; e++) if (cls[e]) { printf("E %d classes %ld labelled %.0f\n", e, cls[e], lab[e]); tot += cls[e]; } printf("TOTAL classes %ld\n", tot); }
    if (maxe < 0) printf("RESULT NONE (no F_%d-free graph on %d vertices with >= %d edges)\n", MM, NN, EE);
    else { printf("RESULT max_edges=%d\nWITNESS", maxe); for (int u = 0; u < NN; u++) for (int v = u + 1; v < NN; v++) if (wit[u] & BIT(v)) printf(" %d-%d", u, v); printf("\n"); }
    return 0;
}
