# A rigidity theorem for one acoustic cone in coupled condensate hydrodynamics

## Abstract

For any number of species with independent positive kinetic tensors and a local interaction, a fourth-order trace identity detects whether the entire acoustic determinant is a power of a single quadratic. It forces all material velocities to agree, the density Hessian to be diagonal, and the density-weighted diagonal stiffness tensors to coincide. This conclusion requires neither a mode decomposition nor semisimple characteristic roots. For local one- and two-body condensate interactions we prove impossibility on every open density set, even at fixed phases and even with tuning. We also bound the size of the exceptional set of microscopic couplings after allowing the equilibrium, its phases and its chemical potential to vary. This answers the negative alternative of the shared-cone problem.

## 1. Class and meaning of the result

Take $N\ge2$ and $d\ge1$. Our analogue media are ideal Hamiltonian potential flows with $N$ canonical pairs, positive densities $n_i$ and phases $\theta_i$ (locally real, periodic modulo $2\pi$). Their action density is
$$
 {\cal L}=-\sum_i n_i\partial_t\theta_i
 -\frac12\sum_i n_i(\nabla\theta_i)^T A_i\nabla\theta_i
 -U(n,\theta).
 \tag{1}
$$
The $A_i$ are real symmetric positive definite $d\times d$ matrices independent of the fields. They can all be scalar inverse masses. We assume $U$ smooth and real, invariant under a common phase shift. The pointwise calculation also allows smooth prescribed spacetime dependence of all coefficients. The parameter and homogeneous-solution statements below take constant coefficients. Work in the open domain where $H=U_{nn}$ is positive definite. In fact the local algebra needs only invertibility and strictly positive diagonal entries.

The main microscopic class uses every real, number-conserving, local one- and two-body interaction. Writing $z_i=\sqrt{n_i}\exp(i\theta_i)$, these are arbitrary real combinations of Hermitian pairs of monomials
$$
 \bar z_i z_j,\qquad \bar z_i\bar z_j z_k z_l .
$$
In particular the detunings $b_i$, the real symmetric density contact matrix $G$, complex coherent couplings on edges $E$, and remaining independent quartic coefficients $q$ give coordinates
$$
 U=b^T n+\tfrac12 n^T G n+W,\qquad
 W=2\sum_{(i,j)\in E}\sqrt{n_i n_j}\,
 \operatorname{Re}\!\left(J_{ij}e^{i(\theta_j-\theta_i)}\right)
 +R_q(n,\theta).
 \tag{2}
$$
Use one orientation per edge and a real basis for the remaining quartics in $R_q$. The complete graph gives the full class. Edges may be omitted. The unrestricted case includes pair conversion, arbitrary coherent phases and unequal kinetic tensors. No common background flow, internal permutation symmetry or simultaneous diagonalization is imposed.

Equation (1) defines an exact idealized medium. Its relation to condensates is the dispersionless hydrodynamic theory obtained by writing the standard kinetic energy $\frac12(\nabla\bar z_i)^TA_i\nabla z_i$ as the phase energy in (1) plus $(\nabla n_i)^T A_i\nabla n_i/(8n_i)$ and dropping this last density-gradient term. This specifies the class independently of the desired factorization. We use the leading eikonal symbol of (1), retaining **all** $N$ phase fields, including ones with lower-order gaps. The order of operations matters. For a dispersive physical realization the acoustic description would require a window above background variation and gap scales and below dispersive scales. No existence of that window for a particular laboratory gas is needed here. The claim is confined to (1), excluding entrainment and density-gradient dispersion. It makes no assertion about high-frequency characteristics of a dispersive Schrödinger equation or the small-momentum curvature of an isolated gapped eigenvalue of that equation.

By one cone we mean that after normalizing the leading coefficient in temporal frequency, the full Fresnel polynomial equals $Q^N$ for a real Lorentzian quadratic $Q$, monic in temporal frequency. This is equivalent to the same condition up to a nonzero scalar since the temporal coefficient will be nonzero. Tuning means confinement to a subset of empty interior in the independent microscopic coefficients. We give quantitative bounds in terms of codimension or Lebesgue measure.

**Theorem.** For (1) let $u_i=A_i\nabla\theta_i$ and $H=U_{nn}$ at the background point.

1. The one-cone condition holds if and only if
   $$
   u_i=u\quad(\text{all }i),\qquad H_{ij}=0\quad(i\ne j),\qquad
   n_i H_{ii} A_i=B\quad(\text{all }i)
   \tag{3}
   $$
   for one vector $u$ and one positive definite matrix $B$. The quadratic is $(\omega-u\cdot k)^2-k^TBk$.
2. At a fixed background, for (2) and fixed other coefficients, the $G$ satisfying the pointwise cone condition form either the empty set or an open ray in the $p=N(N+1)/2$ dimensional space of real symmetric matrices, of codimension $p-1$. Even for a fixed tuned medium of type (2), one cone cannot hold throughout any nonempty open set of densities at fixed phases. This latter assertion allows the velocities to vary with the densities.
3. For any connected coherent graph in (2) with independently variable complex edge coefficients, even the existence of **one** homogeneous rest equilibrium with one cone confines the microscopic parameters to a Lebesgue null set. More precisely, in an $M$ dimensional coefficient space it is covered by countably many smooth images of dimension at most $M-(p-2)$. Fixing total density improves $p-2$ to $p-1$. The bound holds with arbitrary kinetic tensors held fixed, including equal masses. It also holds with the tensors allowed to vary. No nondegeneracy or uniqueness of an equilibrium is required.

These assertions concern all modes and so apply in particular when some are physically inequivalent. Part 2 rules out the arbitrary-background property. Part 3 addresses the additional possibility that a medium adjusts its own equilibrium as its couplings vary.

## 2. The normalized determinant

The equations of (1) are
$$
 \partial_t\theta_i+\tfrac12(\nabla\theta_i)^TA_i\nabla\theta_i+U_{n_i}=0,
 \qquad
 \partial_t n_i+\operatorname{div}(n_i A_i\nabla\theta_i)=U_{\theta_i}.
$$
For variations $r=\delta n$, $f=\delta\theta$ and the diagonal differential operator $\mathcal D_i=\partial_t+u_i\cdot\nabla$, the first equation gives
$r=-H^{-1}(\mathcal D f+U_{n\theta} f)$.
Inserting this expression in the second gives second-order terms
$$
 -\mathcal D H^{-1}\mathcal D f+
 \big(n_i\,\operatorname{div}(A_i\nabla f_i)\big)_i.
$$
Here derivatives of coefficients contribute only lower order. So do the terms from $U_{\theta n}r$, $U_{\theta\theta}f$ and the undifferentiated $f$ inside the formula for $r$. Elimination is exact and reversible because the first equation uniquely recovers $r$. Thus no branch is removed. With Fourier phase $k\cdot x-\omega t$, set
$$
 T=\operatorname{diag}(\omega-u_i\cdot k),\quad
 D=\operatorname{diag}(d_i),\qquad d_i=n_i k^T A_i k.
$$
The normalized determinant is
$$
 F=\det H\,\det(T H^{-1}T-D)
   =\det(T^2-HD).
 \tag{4}
$$
Indeed, multiplying $T H^{-1}T-D$ on the left by $H T^{-1}$ and on the right by $T$ gives $T^2-HD$, since $T$ commutes with $D$. This proves the identity for invertible $T$ and hence at all frequencies by polynomial equality. For $k\ne0$, conjugate by $D^{1/2}$ to obtain
$$
 F=\det(T^2-S),\qquad S=D^{1/2}H D^{1/2}.
 \tag{5}
$$
The matrix $S$ is symmetric with strictly positive diagonal.

## 3. The directional algebra

Fix $k\ne0$. A monic homogeneous quadratic can be written $(\omega-\ell(k))^2-a(k)$ with $\ell$ linear and $a$ quadratic, by completing the square. Set $x=\omega-\ell(k)$ and $V=\operatorname{diag}(v_i)$ with $v_i=u_i\cdot k-\ell(k)$. Consider
$$
 K=\begin{pmatrix}V&I\\S&V\end{pmatrix}.
$$
Its characteristic polynomial is $\det((xI-V)^2-S)$. To see this, put $X=xI-V$. Eliminating the lower left block in $xI-K$ gives $\det X\,\det(X-SX^{-1})$ for invertible $X$, and right multiplication of $X-SX^{-1}$ by $X$ gives the claim. Polynomial equality again handles the exceptional frequencies.

Suppose the characteristic polynomial is $(x^2-a)^N$ for some real $a$. Then
$$
 \operatorname{tr}\big((K^2-aI)^2\big)=0.
 \tag{6}
$$
For completeness, over the complex numbers put an eigenvector first in a basis and repeat on the induced quotient to obtain an upper triangular matrix. Here the characteristic polynomial already splits over the complex numbers, and at each step the quotient polynomial is the previous polynomial divided by the selected linear factor. Every diagonal entry thus squares to $a$, proving (6) even for defective roots.

Write $C=V^2+S-aI$. Direct block multiplication gives
$$
 K^2-aI=\begin{pmatrix} C&2V\\ SV+VS&C\end{pmatrix}.
$$
The trace of its square is
$$
 2\operatorname{tr}(C^2)+8\operatorname{tr}(V^2 S)
 =2\sum_{i,j}C_{ij}^2+8\sum_i v_i^2 S_{ii}.
 \tag{7}
$$
Indeed the two cross products have the same trace, and moving the last factor of $VSV$ to the front preserves trace, by $\operatorname{tr}(AB)=\sum_{i,j}A_{ij}B_{ji}=\operatorname{tr}(BA)$. The last equality in (7) uses symmetry of $C$. Both sums are nonnegative. Strict positivity of $S_{ii}$ forces every $v_i=0$, and the first sum then forces $S=aI$. Conversely these equalities visibly give the power. This argument never infers diagonalizability from a repeated root.

Applying this result at every $k\ne0$ equates all $u_i\cdot k$ with $\ell(k)$, so all $u_i$ agree. Since $d_i>0$, the off-diagonal equations are $H_{ij}=0$. The diagonal equations say $n_i H_{ii} k^T A_i k=a(k)$. Equality of these quadratic forms gives equality of matrices by evaluating at coordinate vectors and sums of two coordinate vectors. Their common matrix is positive definite. Conversely (3) in (4) gives the asserted power, including at $k=0$. The invertible change $(\omega,k)\mapsto(\omega-u\cdot k,k)$ exhibits Lorentzian signature. This proves part 1.

## 4. Fixed backgrounds and variable densities

For fixed data in (2), $H=G+W_{nn}$. Unless velocities coincide and all $A_i$ are positive multiples of the same tensor $A_*$, (3) is impossible. Otherwise write $A_i=\alpha_i A_*$ with $\alpha_i>0$. All solutions are
$$
 G=\operatorname{diag}\left(\frac{c}{n_i\alpha_i}\right)-W_{nn},
 \qquad c>0 .
 \tag{8}
$$
The slope is nonzero, proving the codimension claim. In particular if the densities and phases are part of a homogeneous rest equilibrium, any small change $\Delta G$ can be accompanied by $\Delta b=-\Delta G\, n$ to preserve the first derivatives of $U$ at that equilibrium. This already gives perturbations that preserve the state but split the cone.

For the stronger density assertion, fix phases and suppose (3) holds throughout a small open ball of densities. For $i\ne j$, equality of mixed partial derivatives implies
$$
 \partial_{n_j}H_{ii}=\partial_{n_i}H_{ij}=0.
$$
The common matrix $B(n)=n_i H_{ii}A_i$ therefore has zero derivative in every coordinate $n_j$, by selecting $i\ne j$. It is constant on the ball. For the potential (2) decompose $U=U^{(1)}+U^{(2)}$ into parts homogeneous of degrees one and two in densities. At an interior point $n$ write their Hessians as $H^{(1)},H^{(2)}$. Differentiating the scaling laws twice gives
$$
 H(tn)=t^{-1}H^{(1)}+H^{(2)}
$$
for $t$ near one. Since every off-diagonal entry vanishes throughout that interval, both summands are diagonal. Differentiating the degree-one identity $\sum_i n_i U^{(1)}_{n_i}=U^{(1)}$ gives $H^{(1)}n=0$. Positivity of every density implies $H^{(1)}=0$. Consequently $B(tn)=tB(n)$, contradicting constancy and positive definiteness.

The independent density variations used here are available on solutions. Spatially homogeneous data obey the ordinary equations $\dot n=U_\theta$, $\dot\theta=-U_n$. Around any initial values in the open domain their right-hand side is smooth. To see local existence directly, on a small closed ball bound its norm by $M_0$ and its derivative norm by $M_1$. Over a time interval of length $h$ with $hM_0$ below the ball radius and $hM_1<1$, integration from the center maps continuous paths in the ball to such paths and contracts sup distances by $hM_1$. Iteration converges uniformly by a geometric bound and yields the integral equation, hence a smooth solution. The background is spatially uniform and varies at bounded temporal rates locally, slow relative to the eikonal limit of (1). In particular around an equilibrium the initial rates in a co-rotating frame can be made arbitrarily small by continuity. Restricting to a single stationary state leads to the next, separate bound.

## 5. Eliminating the choice of equilibrium

A homogeneous rest equilibrium has $n$ constant and phases $\theta_i=\phi_i-\mu t$. Its conditions are
$$
 U_\theta(n,\phi)=0,\qquad b+Gn+W_n(n,\phi)=\mu\mathbf 1 .
 \tag{9}
$$
Fix one nonzero direction $k_0$ and put $d_i=n_i k_0^T A_i k_0$. For one cone we necessarily have
$$
 G=\operatorname{diag}(a/d_i)-W_{nn}(n,\phi),\qquad a>0 .
 \tag{10}
$$
Using just one direction enlarges the possible parameter set, which suffices for an upper bound.

Let $e$ be the number of edges and $s$ the number of free real parameters in $q$ together with any variable kinetic tensors. Thus $M=N+p+2e+s$. Set $\phi_1=0$ by common phase invariance and allow all remaining phases to range over the real line. For each edge write
$$
 J_{ij}e^{i(\phi_j-\phi_i)}=x_{ij}+i y_{ij}.
$$
When computing partial derivatives the original $J_{ij}$ are held fixed. The contribution to $U_\theta$ from this edge is $2\sqrt{n_i n_j}\,y_{ij}(\mathbf e_i-\mathbf e_j)$, with $\mathbf e_i$ the $i$th coordinate vector. The contributions from $R_q$ sum to zero over vertices by common phase invariance. Choose a spanning tree of the connected graph. Given all $x$ and all non-tree $y$, the first condition of (9) determines the tree $y$ uniquely and smoothly. Indeed the remaining target has zero sum. At a leaf, its entry specifies the unique incident tree flow, since its weight is nonzero. Subtract that edge contribution and remove the leaf. The residual has zero sum at each step, so the final vertex is satisfied. Only divisions by nonzero weights occur.

Now recover the $J$ by the inverse rotations. Determine $G$ from (10) and $b$ from (9). This smooth parameterization covers every eligible microscopic point, even if many equilibria project to it. Its input dimensions are
$$
 \underbrace{N}_{n}+\underbrace{(N-1)}_{\phi}
 +\underbrace{2}_{\mu,a}+\underbrace{e+(e-N+1)}_{x,\ y\ \mathrm{off\ tree}}
 +s = M-(p-2).
$$
At fixed positive total density one density is determined by the rest, saving one more dimension. A common offset of $b$ is redundant with $\mu$. If offsets are quotiented out, one may set $b_1=0$ and solve for $\mu$ from the first component of (9), lowering both dimensions by one.

For clarity, a smooth image of an open subset of $\mathbb R^m$ in $\mathbb R^M$ with $m<M$ is null. Cover the domain by countably many closed cubes with rational centers and sides contained in it. On each cube a bounded derivative bounds distances by a constant times input distances. Dividing each side into $r$ equal parts, the image is covered by $r^m$ cubes of side at most a constant times $1/r$, with total volume tending to zero. Countable subadditivity gives the result. Here $p-2\ge1$ for every $N\ge2$. Thus even the projected set has empty interior. This proves part 3.

## 6. Nonvacuity and boundaries

Take two species, $A_1=I$, $A_2=2I$, $n_1=n_2=1$, equal phases, $W=-2\lambda\sqrt{n_1 n_2}\cos(\theta_2-\theta_1)$ with $0<\lambda<1/2$. Let
$$
 P=\begin{pmatrix}1&-1\\-1&1\end{pmatrix},\quad
 G=\operatorname{diag}(2,1)-\tfrac{\lambda}{2}P,\quad
 b=-G\mathbf 1+\lambda\mathbf 1 .
$$
This is a rest equilibrium with $\mu=0$. Here $W_{nn}=\lambda P/2$, $H=\operatorname{diag}(2,1)$, $U_{n\theta}=0$ and $U_{\theta\theta}=2\lambda P$. The exact linearized phase equation gives the squared frequencies as eigenvalues of $2|k|^2 I+2\lambda H P$. Since $HP$ has determinant zero and trace three, they are $2|k|^2$ and $2|k|^2+6\lambda$. A gap distinguishes the two branches even though their cones agree. This example lies on (8), and changing $G_{12}=G_{21}$ while compensating $b$ as above immediately destroys that agreement. Indeed an off-diagonal change $\varepsilon$ with $0<|\varepsilon|<1$ leaves $H$ positive definite by its leading minors $2$ and $2-\varepsilon^2$, yet gives the squared characteristic speeds $2\pm\sqrt{2}\,|\varepsilon|$ by the quadratic formula. The density and phase variations remain uncoupled in the quadratic energy, the phase Hessian remains $2\lambda P$, and the spatial stiffness is positive. Hence the quadratic energy at the equilibrium remains positive apart from the uniform common phase. The splitting occurs within locally stable states.

Finally the sign condition in (7) has content. In one dimension take $D=k^2 I$, velocities $1,-1$ and $H$ with both diagonal entries $-1/4$ and both off-diagonal entries $1$. Direct expansion gives $F=(\omega^2-3k^2/4)^2$ despite the unequal velocities. This is outside the prescribed stable density domain. The theorem uses the domain essentially and makes no stability inference solely from a power of the determinant.
