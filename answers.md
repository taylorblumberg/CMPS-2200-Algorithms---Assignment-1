# CMPS 2200 Assignment 01
## Answers

**Name:** Taylor Blumberg


Place all written answers from `assignment-01.md` here for easier grading.

1. **Asymptotic notation**

  - 1a (2 pts): $2^{n+1} \in O(2^n)$ because $2^{n+1} = 2 * 2^{n}$. In asymptotic analysis, we can ignore constants, so $2 * 2^{n} = 2^{n}$ and therefore is in $O(2^n)$

  - 1b (2 pts): $2^{2^n} = 2^{2n}$ Now, let's use The limit theorem to solve this. $\lim_{n \to \infty} \frac{2^{2n}}{2^{n}}$ Using L'Hospital's rule we get: $\lim_{n \to \infty} \frac{4^{n}ln4}{2^{n}ln2} = \lim_{n \to \infty} \frac{4^{n}ln(2^2)}{2^{n}ln2} = \lim_{n \to \infty} \frac{4^{n}2ln2}{2^{n}ln2} = \lim_{n \to \infty} \frac{2^1*4^{n}}{2^{n}} = \lim_{n \to \infty} \frac{2^1}{2^{n}}* \frac{4^{n}}{2^n} = \lim_{n \to \infty} \infty * \frac{4^{n}}{2^n} = \infty$ Since this results in $\infty$, we know that $2^{2^n} \notin O(2^n)$, rather $2^{2^n} \in \Omega(2^n)$
 
  - 1c (2 pts): $n^{1.01} \in O(\mathrm{log}^2 n)$? Using limit theorem:

  $\lim_{n \to \infty} \frac{n^{1.01}}{\mathrm{log}^2 n}$ must use L'Hospital's rule:

$\lim_{n \to \infty} \frac{n^{1.01}}{(\mathrm{logn})^2} = \lim_{n \to \infty} \frac{1.01n^{.01}}{2\mathrm{log}n * \frac{1}{n}} = \lim_{n \to \infty} \frac{1.01n^{.01}}{\frac{2}{n}\mathrm{log}n} = \lim_{n \to \infty} \frac{1.01n^{.01}*n}{2\mathrm{log}n} = \lim_{n \to \infty} \frac{1.01n^{1.01}}{2\mathrm{log}n}$ apply L'Hospital's Rule again:

$\lim_{n \to \infty} \frac{1.01n^{1.01}}{2\mathrm{log}n} = \lim_{n \to \infty} \frac{(1.01)^2n^{0.1}}{\frac{2}{n}} = \lim_{n \to \infty} \frac{(1.01)^2n^{0.1}*n}{2} = \lim_{n \to \infty} \frac{(1.01)^2n^{1.01}}{2} = \infty$ Therefore, since this function grows to infinity, $n^{1.01}$ asymptotically dominates $\mathrm{log}^2 n$, thus $n^{1.01} \notin O(\mathrm{log}^2 n)$, but rather $n^{1.01} \in \Omega(\mathrm{log}^2 n)$

  - 1d (2 pts): Yes, see above reasoning.

  - 1e (2 pts): $\sqrt{n} \in O(\mathrm{log}^3 n)$?

$\lim_{n \to \infty} \frac{\sqrt{n}}{\mathrm{log}^3 n} = \lim_{n \to \infty} \frac{\sqrt{n}}{(\mathrm{log} n)^3}$ Use L'Hospital's rule:

$\lim_{n \to \infty} \frac{\sqrt{n}}{(\mathrm{log} n)^3} = \lim_{n \to \infty} \frac{\frac{1}{2}n^{\frac{-1}{2}}}{3(\mathrm{log}n)^2 * \frac{1}{n}} = \lim_{n \to \infty} \frac{\frac{1}{2}n^{\frac{-1}{2}}*n}{3(\mathrm{log}n)^2} = \lim_{n \to \infty} \frac{\frac{1}{2}n^{\frac{1}{2}}}{3(\mathrm{log}n)^2} = \lim_{n \to \infty} \frac{n^{\frac{1}{2}}}{6(\mathrm{log}n)^2}$ Apply L'Hospital Again...

$\lim_{n \to \infty} \frac{n^{\frac{1}{2}}}{6(\mathrm{log}n)^2} = \lim_{n \to \infty} \frac{\frac{1}{2}n^{\frac{-1}{2}}}{12\mathrm{log}n * \frac{1}{n}} = \lim_{n \to \infty} \frac{\frac{1}{2}n^{\frac{-1}{2}} * n}{12\mathrm{log}n} = \lim_{n \to \infty} \frac{n^{\frac{1}{2}}}{24\mathrm{log}n}$ Apply L'Hospital Again:

$\lim_{n \to \infty} \frac{n^{\frac{1}{2}}}{24\mathrm{log}n} = \lim_{n \to \infty} \frac{\frac{1}{2}n^{\frac{-1}{2}}}{\frac{24}{n}} = \lim_{n \to \infty} \frac{\frac{1}{2}n^{\frac{1}{2}}}{24} = \infty$. Again, this means that $\sqrt{n}$ asymptotically dominates $\mathrm{log}^3 n$, and therefore $\sqrt{n} \notin O(\mathrm{log}^3 n)$



  - 1f (2 pts): Yes. See above work. Since $\sqrt{n}$ asymptotically dominates $\mathrm{log}^3 n$, $\sqrt{n} \in \Omega(\mathrm{log}^3 n)$

  - 1g (2 pts): Prove $o(g(n)) \cap \omega(g(n))$ is the empty set.

  Assume $f(n) \in o(g(n))$. This means that for every c, $f(n) \le c*g(n)$.
  Also assume that $f(n) \in \omega(g(n))$, meaning that for every c, $f(n) \ge c*g(n)$. Let's assume, now, that $c=2$. This yeilds that

$2g(n) \le f(n) \le 2g(n)$ 

$g(n)$ ($c=1$) is **strictly** less than $2g(n)$. Therefore, we can write the following:

$f(n) \in \omega(g(n))$: $g(n) < 2g(n) \le f(n) $

$f(n) \in o(g(n))$: $f(n) < g(n) \le 2g(n)$

Yeilding: $g(n) < 2g(n) \le f(n) < g(n) \le 2g(n)$ (also  yeilds $2g(n) \le f(n) < g(n)$ which also isn't possible.) Therefore, 

Therefore, $g(n) < f(n) < g(n)$, but this is not possible. This means that there is no value $c$ such that $f(n) \in o(g(n))$ and that $f(n) \in \omega(g(n))$ and thus it must be an empty set.

2. **SPARC to Python**

  - 2b (3 pts): The foo function tells you the value of the ith index (indicated by x) of the fibonnacci series for all x >=0. If x < 0, it returns x since there aren't "negative" indicies of the fibonnaci series.

3. **Parallelism and recursion**

  - 3b (4 pts): The work of  the iterative algorithm is $W(n) \in \Theta(n)$ because all the operations are constant-time besides the for loop which loops through every single element in the list. The span is also $S(n) \in \Theta(n)$ for similar reasons. It must do all the operations for index 0 before it can move onto the next index, and so on.

  - 3d (4 pts): Slicing each list in half is $(n/2)$ because we are copying half of the list, thus iterating over each element to the midpiont, but we must multiply this by 2 because we do it for both the left and right side of the list. $W(n) = 2*W(n/2) + O(1)$ But what is $W(n/2)$, or rather, each recursive call? For each recursive call, we keep splitting the list in half until we get to a list size of 1 and then perform constant time operations. When splitting this into a binary tree with levels, at each level we are still performing an operation for a total of n items (n = length of mylist), and there are $\mathrm{log}n$ levels. Therefore, the work of the recursive calls is $(\mathrm{log}n) * n$. After all the recursive calls, the rest of the operations are just constant time ($O(1)$). Therefore, for the whole function, we have $ W(n) = 2*O(n\mathrm{log}n) + O(1) $. Therefore, $W(n) \in O(n\mathrm{log}n)$.

  Now, the span follows the same logic since this algorithm runs sequentially. Nothing is split into different processors. Thereofore, the span of the seequantial algorithm is just based upon the length of the list. So, $S(n) \in O(n)$.

  - 3e (5 pts): For the parallleized version of this algorithm (with infinite processors), the recursive calls of the left and right sides would run at the same time. Since the total number of operations is the same, the work stays the same as 3d, but the span will be less in the parallelized version. The span would just be the bigger of the two halves of the list. $S(n) = max(S(n/2), S(n/2)) $. Well, $S(n/2) \in O(\mathrm{log}n)$ because you are performing the operations level by level at the same time instead of sequantially where you must multiply it by n elements. Therefore, $S(n) \in O(\mathrm{log}n)$.