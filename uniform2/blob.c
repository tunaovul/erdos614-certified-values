/* blob.c -- two-blob profile check for Erdos #614 (see context/Erdos614/attempts/uniform_2.md, section 2).
 * H = S u U, |S| = ns, delta(H[S]) >= 2, every u in U has <= 1 neighbour in S (T = set of attached u).
 * Necessary condition for H to be F_m-free, for X subset of U, |X| = j, W subset of S, |W| = r = m-j:
 *   X has no vertex of X-degree 0, E1(X) = {X-degree 1} subset of T, a = |E1(X)| <= 2   ("demand (r,a)")
 *   and W "covers" the attachment points of E1(X)  ==> X u W has min degree >= 2: forbidden.
 * S-profile bit (r,a): c0 = some W of size r has delta >= 2; c1 = for EVERY s some W covers s; c2 = for EVERY
 * pair (s1,s2) (s1 = s2 allowed) some W covers it.  F_m-free ==> demand(U,T) & profile(S) = 0.
 *   blob S m ns out   < dump   : table best e(S) per profile (delta(S) >= 2 only)
 *   blob U m nu flag out < dump: table best e(U)+|T| per demand; flag=1: require deg_U(u)+[u in T] >= 2;
 *                                 flag=2: require delta(U) >= 2 (boundary case, delta(H) >= 3)
 *   blob C sfile ufile target  : max over compatible pairs; lists demands reaching target
 * dump lines: "level w0 w1 w2" as written by gen.c (bit j(j-1)/2+i <-> edge {i,j}, i<j). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define NB 24
static int n; static uint32_t A[16];
static int dec(unsigned long long w) { int e = 0; for (int i = 0; i < n; i++) A[i] = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) { int b = j * (j - 1) / 2 + i; if (w >> b & 1) { A[i] |= 1u << j; A[j] |= 1u << i; e++; } } return e; }
int main(int argc, char **argv) {
    char mode = argv[1][0];
    if (mode == 'C') {
        signed char *bs = malloc(1 << NB), *bu = malloc(1 << NB);
        FILE *f = fopen(argv[2], "rb"); fread(bs, 1, 1 << NB, f); fclose(f);
        f = fopen(argv[3], "rb"); fread(bu, 1, 1 << NB, f); fclose(f);
        int target = atoi(argv[4]);
        for (int b = 0; b < NB; b++) for (uint32_t x = 0; x < (1u << NB); x++) if (x >> b & 1) { if (bs[x ^ (1u << b)] > bs[x]) bs[x] = bs[x ^ (1u << b)]; }
        int best = -1; long cnt = 0;
        for (uint32_t d = 0; d < (1u << NB); d++) { if (bu[d] < 0) continue; int s = bs[(~d) & ((1u << NB) - 1)]; if (s < 0) continue;
            int tot = s + bu[d]; if (tot > best) best = tot;
            if (tot >= target) { cnt++; if (cnt <= 40) printf("REACH demand=%06x valU=%d bestS=%d total=%d\n", d, bu[d], s, tot); } }
        printf("RESULT max total e(S)+e(U)+|T| over compatible (profile,demand) = %d ; target %d ; demands reaching target: %ld\n", best, target, cnt);
        return 0;
    }
    int m = atoi(argv[2]); n = atoi(argv[3]); int flag = 0; const char *out;
    if (mode == 'U') { flag = atoi(argv[4]); out = argv[5]; } else out = argv[4];
    signed char *best = malloc(1 << NB); memset(best, -1, 1 << NB);
    char line[256]; long ng = 0; uint32_t full = (1u << n) - 1;
    static int pc[1 << 12]; for (int x = 0; x < (1 << 12); x++) pc[x] = __builtin_popcount(x);
    while (fgets(line, sizeof line, stdin)) {
        int lev; unsigned long long w; if (sscanf(line, "%d %llx", &lev, &w) != 2 || lev != n) continue;
        int e = dec(w); int mind = 99; for (int v = 0; v < n; v++) if (pc[A[v]] < mind) mind = pc[A[v]];
        if (mode == 'S') {
            if (mind < 2) continue; ng++;
            uint32_t c0 = 0, c1[16], c2[16][16]; memset(c1, 0, sizeof c1); memset(c2, 0, sizeof c2);
            for (uint32_t W = 3; W <= full; W++) { int r = pc[W]; if (r < 2 || r > m - 2) continue;
                uint32_t Z = 0, E1 = 0; int nd = 0; uint32_t t = W;
                while (t) { int v = __builtin_ctz(t); t &= t - 1; int d = pc[A[v] & W]; if (d < 2) { if (++nd > 2) break; if (d) E1 |= 1u << v; else Z |= 1u << v; } }
                if (nd > 2) continue;
                if (nd == 0) { c0 |= 1u << r; c1[r] |= W; t = W; while (t) { int v = __builtin_ctz(t); t &= t - 1; c2[r][v] |= W; } }
                else if (nd == 1) { if (E1) { int s = __builtin_ctz(E1); c1[r] |= E1; c2[r][s] |= W; t = W; while (t) { int v = __builtin_ctz(t); t &= t - 1; c2[r][v] |= E1; } }
                                    else { int s = __builtin_ctz(Z); c2[r][s] |= Z; } }
                else if (!Z) { int s1 = __builtin_ctz(E1), s2 = __builtin_ctz(E1 & (E1 - 1)); c2[r][s1] |= 1u << s2; c2[r][s2] |= 1u << s1; }
            }
            uint32_t prof = 0;
            for (int r = 2; r <= m - 2 && r <= n; r++) { int b = (r - 2) * 3; if (b + 2 >= NB) break;
                if (c0 >> r & 1) prof |= 1u << b; if (c1[r] == full) prof |= 1u << (b + 1);
                int all = 1; for (int v = 0; v < n; v++) if (c2[r][v] != full) all = 0; if (all) prof |= 1u << (b + 2); }
            if (e > best[prof]) best[prof] = e;
        } else {
            if (mind < 1) { if (flag) continue; } if (flag == 2 && mind < 2) continue; ng++;
            static uint32_t xe1[1 << 12]; static signed char xbit[1 << 12];
            for (uint32_t X = 1; X <= full; X++) { xbit[X] = -1; int j = pc[X]; int r = m - j; if (j < 2 || r < 2) continue;
                uint32_t E1 = 0; int ok = 1; uint32_t t = X;
                while (t) { int v = __builtin_ctz(t); t &= t - 1; int d = pc[A[v] & X]; if (d == 0) { ok = 0; break; } if (d == 1) E1 |= 1u << v; }
                if (!ok || pc[E1] > 2) continue; int b = (r - 2) * 3 + pc[E1]; if (b >= NB) continue; xbit[X] = b; xe1[X] = E1; }
            uint32_t need = 0; for (int v = 0; v < n; v++) if (pc[A[v]] < 2) need |= 1u << v;
            for (uint32_t T = 0; T <= full; T++) { if (flag && (need & ~T)) continue;
                uint32_t D = 0; for (uint32_t X = 3; X <= full; X++) if (xbit[X] >= 0 && !(xe1[X] & ~T)) D |= 1u << xbit[X];
                int val = e + pc[T]; if (val > best[D]) best[D] = val; }
        }
    }
    FILE *f = fopen(out, "wb"); fwrite(best, 1, 1 << NB, f); fclose(f);
    long np = 0; for (uint32_t x = 0; x < (1u << NB); x++) if (best[x] >= 0) np++;
    printf("mode %c m=%d n=%d flag=%d: graphs used %ld, distinct profiles %ld\n", mode, m, n, flag, ng, np);
    return 0;
}
