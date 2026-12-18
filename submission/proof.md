# Adding a block to a weighted exchange ferromagnet

**PC-90256: Xinglang Zhang and Zhiqing Cui**

## 1. The comparison and the operation

For a finite graph $G$ with arbitrary nonnegative edge rates use
$$
 E_\lambda(G)=\lambda_{\min}\left(\sum_{i<j}w_{ij}[I-\rho_\lambda((ij))]\right)
$$
in the Specht module of shape $\lambda$. Say $G$ has loss at most $K$ if
$$
 E_\sigma(G)\le K E_\tau(G)\qquad(\sigma\unrhd\tau),
$$
where dominance means all row prefix sums are at least as large. We include the trivial shape and allow zero energies. Alon's Conjecture 1.5 [1] asks for $K=3/2$ on **all** such graphs.

**Block theorem.** Let $K\ge3/2$ and let the old graph $A$ on $a\ge1$ sites have loss at most $K$. Add $b\ge1$ sites, giving **every** new-old pair rate $w\ge0$. The resulting graph has loss at most the **same** $K$ in either case:

1. All new-new rates are a common $v\ge0$, arbitrary relative to $w$.
2. The new-new rates are $w$ plus those of an arbitrary nonnegative graph $B_0$ on the new sites having loss at most $K$.

For example, add independent sets successively with $v=0$ and common $w=1$ at each addition. This proves the conjectured comparison for complete multipartite graphs, including all parts of arbitrary sizes. The rate can also change from one addition to the next. There is no multiplication of losses across additions. The constant $3/2$ cannot decrease for the whole class: it contains the stars of even order at least four from [1, Theorem 4.5]. A smallest counterexample to the conjecture cannot admit either decomposition (in case 2 it suffices that the residual rates are nonnegative, since the residual graph is smaller).

The earlier proposal [2] handled uniform additions of one or two sites, and general joins in the two-row sectors. Here there is **no** row restriction. The result is partial on PC-90256: arbitrary joins of two graphs known to satisfy the comparison are not covered if neither side meets the additional conditions.


## 2. The two extremal branch costs

Use $t$ for a full partition, $u$ for a subdiagram of size $a$, and $v_*$ for a partition of $b$ (distinct from the scalar $v$). Write $t^\top$ for conjugation, $r_i=t_i-u_i$ for the row lengths of the skew diagram and $c_j=t^\top_j-u^\top_j$ for its column lengths. Pad by zeros and let $\operatorname{sort}$ mean decreasing rearrangement without zeros. Define
$$
 \theta_t=\binom{|t|}{2}-\sum_{(i,j)\in t}(j-i),
 \qquad D(t,u)=\theta_t-\theta_u .
$$
The first is the complete-graph scalar for rate one [1, Lemma 4.2; 3, §4]. It decreases up the dominance order by the box content formula.

Restrict to the old and new symmetric groups. On a constituent $u\boxtimes v_*$ in $t$ the cross term at unit rate is the scalar $D(t,u)-\theta_{v_*}$ by subtracting the two internal complete graphs. The possible $v_*$ have Littlewood–Richardson coefficient $c^t_{u,v_*}>0$. For **each** $u\subseteq t$ the least and greatest among these $v_*$ in dominance are respectively
$$
 v_-=\operatorname{sort}(r),\qquad
 v_+=\operatorname{sort}(c)^\top. \tag{1}
$$
The first assertion is Cesi's Lemma 5.11 [3]; conjugation gives the second, by twisting all representations by sign and reversing dominance. Alternatively, for the second fill each skew column from its top with successive positive integers starting at 1. Rows are weakly increasing, since the column starts move up to the right. Every entry larger than 1 has its predecessor immediately above it, giving the lattice word condition [4]. No filling can use the first $k$ letters more than $\sum_j\min(k,c_j)$ times.


The minimum cross scalar for fixed $u$ is
$$
 h(t,u)=D(t,u)-\theta_{v_-}
       =ab-X+I(r),\qquad X=\sum_i u_i r_i,\quad
 I(r)=\sum_{i<j}(r_j-r_i)_+ . \tag{2}
$$
Indeed the content of a row list $z$ is $\sum_i(\binom{z_i}2-(i-1)z_i)$. Splitting at $u$ adds $X$ to the two separate contents, and sorting $r$ increases its content by $I(r)$, by counting each inverted pair once in adjacent sorting. Also
$$
 D(t,u)=ab-X+\sum_{i<j}r_i r_j+P(r),\qquad
 P(z)=\sum_i(i-1)z_i. \tag{3}
$$
Cesi's proof of the multipartite spectral gap uses a monotone relaxation based on dot products [3, Propositions 5.8–5.10]. For the sector comparison we must retain the sorting correction in (2) and control the old shape at the same time.

When $0\le v\le w$, the exact minimum in the full sector is
$$
 E_t(G)=\min_{u\subseteq t,\ |u|=a}
 \{E_u(A)+(w-v)h(t,u)+vD(t,u)\}. \tag{4}
$$
Indeed the unsimplified addition is $wD+(v-w)\theta_{v_*}$, minimized at $v_-$. When the new graph is $w$ times the complete graph plus $B_0$, it is instead
$$
 E_t(G)=\min_{u,v_*:\ c^t_{u,v_*}>0}
 \{E_u(A)+w D(t,u)+E_{v_*}(B_0)\}. \tag{5}
$$
The internal minima add since the two internal operators act on separate factors. Case (5) includes $v\ge w$ by using a uniform residual graph.


## 3. Matching columns and proving (5)'s comparison

**Column criterion.** Suppose $s\unrhd t$, and $u'\subseteq s$ has size $a$. If the column indices of all $b$ skew boxes of $s/u'$ can be matched to those of $t/u$ without decreasing any, then
$$
 D(s,u')\le\tfrac32 D(t,u). \tag{6}
$$
Indeed list each skew set in decreasing column order and, within a column, from bottom to top. This is a corner-removal order: the retained subdiagram is left- and top-justified. Take a matching with upper column $J$ at least the lower column $j$. Every upper first-column box must be matched to a lower first-column box. Match these upper boxes bottom first to the **bottommost** available lower first-column boxes in the same order, permuting the lower first-column partners as necessary. This preserves the column inequalities. For such pairs the upper row $I$ is at most the lower row $i$ since $s$ initially has at most as many rows as $t$.

We match terms of a **sum**, not necessarily simultaneous removal steps. Write $l$ for the size just before the upper removal. The two lists of pre-removal sizes are both $a+b,\ldots,a+1$, so in the sum we may use the upper size for both size terms. Therefore
$$
 3D(t,u)-2D(s,u')=\sum_{\rm pairs}\big[l-J+3i-1-2I+3(J-j)\big].
$$
For $J\ge2$ the summand is nonnegative by $l\ge IJ$ and $i\ge1$. For $J=1$ we have $j=1$ and $I\le i$, again giving a nonnegative term. This proves (6). This is the summed version of the one-box estimate of [1,2].

**A succession of horizontal strips.** For (5) we will find $u'\unrhd u$ satisfying (6) with $v_+(s,u')\unrhd v_+(t,u)$. From $t$ remove the skew diagram by strips: at step $f=1,\ldots,\max c_j$ remove one box in each column with $c_j\ge f$. The resulting column heights are $\max(u^\top_j,t^\top_j-f)$, a partition.

Lift each horizontal strip as in [2, join.md]. Before a step, upper column heights have prefix sums no larger than the lower ones by conjugate dominance. Thus the upper diagram is at least as wide. Initially mark the same columns above as below. Within each plateau of equal upper height push the marks to the rightmost positions of that plateau, and shorten the marked columns by one.


The prefix property persists at plateau endpoints since the numbers removed there agree cumulatively. Within a plateau the upper shortened heights differ by at most one. If the upper prefix first exceeded the lower, the current lower height would be at least one smaller than the current upper height, hence no larger than any remaining upper height there. The excess would persist to the endpoint, a contradiction. Thus $u'\unrhd u$ at the end. Each strip moved only rightward, proving (6).

Write $c'$ for the resulting skew column lengths above. For any $k$ columns the total removed above is at most
$$
 \sum_{f\ge1}\min(k,\#\{j:c_j\ge f\})
 =\sum_{j=1}^k \operatorname{sort}(c)_j .
$$
Hence $\operatorname{sort}(c)$ dominates $\operatorname{sort}(c')$, exactly the desired comparison of the conjugates in (1). Starting from a minimizing pair in (5) for $t$, take $u'$ and $v_+(s,u')$ for $s$. This latter shape dominates the original $v_*$ by transitivity. Apply the two internal loss bounds and (6) term by term. This proves the assertion for (5).

## 4. Lifting the old rows when $0\le v\le w$

For (4), we will lift $u$ to $u'\unrhd u$ in $s$ so that **simultaneously**
$$
 h(s,u')\le\tfrac32 h(t,u),\qquad D(s,u')\le\tfrac32 D(t,u). \tag{7}
$$
The lift is different from Section 3. Call the boxes of $u$ old and those of $r=t-u$ new. Use
$$
 H=\#\{i:u_i>0\},\quad z=\#\{i:u_i>0,\ r_i=0\},\quad
 e=\sum_{i>H}r_i .
$$
Thus $z$ counts old-only rows and $e$ counts exterior new boxes. Use the **small** rule for the entire chain if initially $e\le b/2$, and the **large** rule otherwise.


Choose a chain of partitions from $t$ to $s$ moving one box up at each step [3, §5]. For the following local rule $t,u,r$ denote the current shapes and difference. Move a box of the full shape from row $j$ to row $i<j$.

- Small rule: move a new box if $r_j>0$, otherwise move an old box.
- Large rule: do the same, except also move an old box if $r_j=1,\ u_j>0,\ r_i>0$.

Moving a new box leaves $u$ unchanged. For an old move replace $u$ by the decreasing rearrangement of $u+\mathbf e_i-\mathbf e_j$. This dominates the previous $u$ since the unsorted vector already has no smaller prefix sums. It fits under the new full shape: before sorting it fits entrywise, hence also after sorting against a decreasing bound by monotonicity of order statistics. Define the new row differences by subtraction.


**Common invariants.** The overlap $X$ never decreases. For a new move its increment is $u_i-u_j\ge0$. For an old move the increment before sorting is $r_i-r_j\ge0$ by the rule. Sorting further maximizes the dot product of the old counts with the full shape, leaving their squared norm unchanged. Also the sum of column indices of the new boxes never decreases. For a new move its increment is $t_i+1-t_j$; for an old move subtract also $u_i+1-u_j$, giving $r_i-r_j$. Indeed the column multiset of a diagram depends only on the multiset of row lengths.

**Small rule.** Here $e$ cannot increase. A new move is upward; an old move preserves $H$ unless $u_j=1$ and $r_j=0$. In that exception row $j$ was the last row of the full shape (a removable singleton), and after deletion there are no exterior boxes. With $H$ fixed, the exterior box count is just the number of full boxes below row $H$.

In fact all new column indices can be matched without decreasing any. For a new move replace $t_j$ with $t_i+1$ in the multiset. For an old move $u_j=t_j$, so the loss of column $t_j$ in the full diagram cancels that in the old one. The net replacement among the new boxes is $u_i+1$ by $t_i+1$, allowing equality. This gives the second part of (7) by (6).

**Large rule.** Now $z$ cannot increase. When moving a new box, the only potential increase is if $r_j=1$ and $u_j>0$. The rule then requires $r_i=0$, so row $i$ ceases to be old-only, paying for it.

For an old move, sorting means that the increase of $u_i$ takes effect at the first row $k$ of its old plateau, and the decrease of $u_j$ at the last row $l$ of its old plateau. This is true also for a common plateau; $k\le i<j\le l$. Away from these four indices nothing changes.


- If $k=i$, the local new count is unchanged and the old count was already positive. If $k<i$, legality gives $t_k>t_i$, hence $r_k>r_i$. An old-only row can be created at $k$ only when $r_k=1$; then $r_i=0$ and $i$ ceases to be old-only.
- If $l=j$, the new count is unchanged at $j$ and $z$ cannot increase there. If $l>j$, then $t_l<t_j$ by legality, so $r_l<r_j$. The rule for an old move gives $r_j\le1$, hence $r_j=1,\ r_l=0$. Row $l$ ceases to be old-only, compensating for row $j$.

This proves the invariant. We next turn these local properties into the two bounds for the **endpoints**, without multiplying losses along the chain.

## 5. Bounding the sorting cost

Restore $t,u,r,H,z,e,X$ to their initial meanings and use primes for the endpoint $s,u',r',H',z',e',X'$. For the final diagram and each $j$ with $r'_j>0$, compare
$$
 I_j=\sum_{i<j}(r'_j-r'_i)_+\qquad\text{to}\qquad
 B_j=\tfrac12 r'_j(a-u'_j).
$$
Always $I_j\le\sum_{i<j}(u'_i-u'_j)\le a-u'_j$ since $s$ is decreasing. Thus $I_j\le B_j$ if $r'_j\ge2$. For $r'_j=1$ and $u'_j>0$, every contributing earlier row has $r'_i=0$ and $u'_i\ge u'_j+1\ge2$. Its unit contribution is again covered by $B_j$ in the aggregate, since $2I_j\le a-u'_j$. The only possible excess is at **exterior singletons**, $r'_j=1,u'_j=0$, where $I_j=z'$ and $B_j=a/2$.


For the large rule, the sum of positive excesses is at most
$$
 b(z'-a/2)_+\le b z'/2\le b z/2\le e z\le I(r).
$$
Indeed every initial exterior box contributes once against each old-only row. For the small rule suppose $z'>a/2$, the only case needing attention. Since $e'\le e\le b/2$ and $b>0$, there is a mixed row, so $H'\ge z'+1$. At any mixed row we have
$$
 I_j\le\sum_{i<j}(u'_i-u'_j)\le a-H'-(u'_j-1).
$$
The right side counts at most the budget of old boxes beyond column one outside row $j$. Thus
$$
 \frac{B_j-I_j}{r'_j}\ge H'-a/2+u'_j/2-1\ge z'-a/2.
$$
There are $b-e'\ge e'$ mixed new boxes, enough to pay every exterior singleton excess.


Consequently in both cases
$$
 h(s,u')\le ab-X'+\tfrac12(ab-X')+I(r)
 \le \tfrac32 h(t,u),
$$
as $X'\ge X$. This is the first part of (7).

## 6. Bounding the remaining drop for the large rule

It remains to show $D(s,u')\le3D(t,u)/2$ when $e>b/2$. Let $\Delta=P(r')-P(r)$ using (3). Since $D$ is a constant depending on the two sizes minus the content of the new boxes, the column-sum invariant gives
$$
 D(s,u')-D(t,u)\le\Delta.
$$
We use two upper bounds for $\Delta$ and a common lower bound for $D(t,u)$.

First $P(s)\le P(t)$ by dominance, and $P$ is additive on row lists. Thus $\Delta\le P(u)\le a(H-1)/2$, the last bound following by pairing opposite rows in a decreasing list. Second $P(r)\ge He$, while
$$
 P(r')\le Hb+\binom b2 .
$$
Indeed $H'\le H$ by dominance. In row order, new box number $k$ is at most in row $H+k$, because beyond $H$ every nonempty row consists entirely of new boxes. Finally $X\le(a-H+1)(b-e)$ since only mixed new boxes can contribute. The pair sum in (3) includes every pair with one exterior and one nonexterior new box. Hence
$$
 D(t,u)\ge ab-(a-H+1)(b-e)+e(b-e)+He
           =ae+Hb+(b-e)(e-1).
$$

If $b\ge2a/3$, this last expression is at least $b(a/2+H)\ge aH$, since $e\ge1$ and $H\le a$. This suffices by the first upper bound. If $b\le2a/3$, use
$$
 2\Delta\le 2H(b-e)+b(b-1)\le Hb+b(b-1).
$$
The concave function $ae+(b-e)(e-1)$ on $[b/2,b]$ is at least $b(b-1)$: check the endpoints $ab/2+b^2/4-b/2$ and $ab$ using $a\ge3b/2$. Thus again $2\Delta\le D(t,u)$.

This finishes (7). In (4) take a minimizing $u$ for $t$ and the constructed $u'$ as trial shape for $s$. Apply the old comparison to $E_{u'}(A)$ and (7) to the two terms with nonnegative coefficients. This proves the block theorem, including vanishing rates and energies.


## Checks and limit of the result

The arguments are analytic. As finite diagnostics, lifts.py tests 36,680 strict dominance and inner-shape choices up to size ten, including both exterior regimes. Separately lr.py enumerates lattice words, checks the extremal shapes in (1) and minimizes over the actual allowed new constituents at five pairs of rates up to size nine. These tests neither certify nor assume a numerical approximation for the old sector energies. The remaining difficulty for a general uniform join is that a nonuniform new graph need not favor either extreme shape, and arbitrary networks need not decompose as uniform joins at all.

## References

1. G. Alon, [Spectral comparison on Specht modules and mixing of the interchange process](https://arxiv.org/pdf/2610.22151v1), Conjecture 1.5, Lemmas 4.2–4.3 and Theorems 4.4–4.5.
2. X. Zhang and Z. Cui, [PC-90256, proposal #2501](https://github.com/OpenRSI-Foundation/physics-commons/issues/2501), [fixed prior materials](https://github.com/DelicateNorman/pc-open-questions-20261216/tree/eabaa0e009a49a6a42100c2bf376bf4324272b0d/exchange), especially join.md.
3. F. Cesi, [On the eigenvalues of Cayley graphs on the symmetric group generated by a complete multipartite set of transpositions](https://arxiv.org/pdf/0902.0727v2), §§4–6, especially Propositions 5.8–5.10 and Lemma 5.11.
4. SymCat, [Littlewood–Richardson tableaux](https://www.symmetricfunctions.com/littlewoodRichardson.htm#lrTableaux), tableau and word conventions.
