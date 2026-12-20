# Proxy Advantage and Effort Allocation
Metacontextual reliance on observable proxies that have no necessary bearing on the latent internal trait they're meant to approximate incentivises those with more proxy to invest less in the latent internal trait. 

## 1. Overview

When agents experience worse outcomes they're often assumed to have insufficient merit or some moral deficiency that justifies the failure, i.e., they deserve it. This relies on the erroneous assumptions that agent's can expect the same return on investment per opportunity afforded to them and that they had they're afforded the same opportunities. In reality, agent's can expect differential evaluations based on traits that have no necessary bearing on the outcome and cannot normatively justify the disadvantage. Not only does this fact show that the overarching inference from outcome to merit/deficiency is fallacious, it has the further consequence of showing that the exact opposite relationship might be true; that those with better outcomes have *less* of the latent internal trait/merit that the metacontext insists justifies the reward. 

## 2. Model

Agents are instances of an Agent class parameterised by $$(P, c, \gamma)$$ and choose a level of investment $$I \geq 0$$ into a latent internal trait to maximise expected utility given these parameters and the metacontextual space of evaluators. Latent internal trait production exhibits diminishing returns:

$$T(I) = I^{\gamma}$$

and investment is costly and convex:

$$C(I) = \frac{c}{2}I^2$$

with:

- $$P$$ (proxy value) denoting the agent's proxy as it enters the evaluator's perception.
- $$c > 0$$ (investment cost) determining the agent's convex cost of cultivating the internal trait.
- $$0 < \gamma < 1$$ determining the how fast trait production saturates. 

Evaluators are instances of an Evaluator class parameterised by $$(\alpha, \beta)$$ where:

- $$\alpha$$ controls the weight they place on the proxy.
- $$\beta$$ controls the weight they place on the latent trait.

Evaluators' evaluations are given by a noisy linear combination of the proxy value $$P$$ and the trait value $$T$$:

$$x = \alpha P + \beta T(I) + \varepsilon$$

where $$\varepsilon \sim \mathcal{N}(0, \sigma^2)$$ represents the evaluation noise. 

Two scenarios are considered in the simulation:

- Perfect evaluation ($$\sigma^2 = 0$$), which gives the agent's expected optimal investment in the trait
- Noisy evaluation ($$\sigma^2 > 0$$)

The social reward is given by a sigmoid function:

$$R(x) = \frac{1}{1 + e^{-x}}$$

This captures saturation effects: beyond a point, additional perceived value yields diminishing social returns.

Crucially, evaluative rewards depend on the *perceived* proxy value, which might align with its value in reality, but need not necessarily do so. I won't labour to make this point at every instance of mentioning the proxy however, because from the evaluator's point of view, at the time of evaluation, there might as well be no difference. Whether the proxy in reality is ontologically fixed (e.g. height), costly but attainable (e.g. credentials), or entirely signal-based (e.g. self-reported attributes) is immaterial for the incentive structure. 

Agents maximise utility:

$$U(I) = R(x) - C(I)$$

by solving:

$$I^* = \arg \max_{I \geq 0} U(I)$$

via numerical optimisation.

The Metacontext is an instance of the Metacontext class parameterised by two lists: evaluators and weights (how much each evaluator is weighted). 

## 3. Results

![curve of optimal investment vs proxy value](images/proxy-advantage-2.png)
Figure 1: simulation for $$300$$ agents with proxy values linearly spaced in $[-6,6]$, $c = 0.1$, $\gamma = 0.5$, 1 evaluator with $\alpha = 1.0$ and $\beta = 2.0$, $\sigma^2 = 0.1$.

The simulation produces:

- A curve representing the expected optimal investment $$I^* (P)$$.
- A noisy scatter of realised optimal investments under noisy evaluation.
- equal-reward contours, all points on which have equal $$r = \frac{1}{1 + e^{-x}}$$

**Proposition 1: The relationship between optimal investment and proxy value given a single linear evaluator**

For a single linear evaluator with $$\alpha, \beta > 0$$, trait production $T(I) = I^\gamma$ with $\gamma > 0$, sigmoid reward function $R(x) = \frac{1}{1 + e^{-x}}$, and agents with constant $c > 0$ that optimise $I^* = \arg \max_{I \geq 0} (R(x) - \frac{c}{2} I^2)$ under perfect evaluation:

$$x < 0 \Leftrightarrow \large \frac{\partial I^\*}{\partial P} > 0, \qquad x = 0 \Leftrightarrow \large \frac{\partial I^\*}{\partial P} = 0, \qquad x > 0 \Leftrightarrow \large \frac{\partial I^*}{\partial P} < 0.$$

**Corollary 1: Peak effort occurs at a negative proxy value**

Proof:

$$
\large \frac{\partial I\^\*}{\partial P} = 0  \implies  x = \alpha P_{\text{peak}} + \beta T(I_{\text{peak}}\^\*) = 0 \implies P_{\text{peak}} = - \frac{\beta T(I_{\text{peak}}^*)}{\alpha}.$$

And since $I, \gamma > 0$, $T(I_{\text{peak}}\^\*) = {I_{\text{peak}}\^\*}^\gamma > 0$. It follows that $P_{\text{peak}} < 0.$


**Corollary 2: Proxy-advantaged agents are disincentivised from investing because of their already favourable evaluation**

Proof:

For $$\alpha, \beta > 0,$$ any agent with $$P \geq 0$$ has $x = \alpha P + \beta {I^\*}^\gamma > 0$. By Proposition 1, $\large \frac{\partial I^\*}{\partial P} < 0$. Thus optimal investment decreases with proxy value or all agents who _aren't disadvantaged_ by their proxy. 

The simulation reveals 3 distinct regimes:

1. **High proxy agents**

    - Receive relatively high perceived value, even at low investment in the latent internal trait.
    - Have weaker marginal incentives to cultivate the trait.
    - Invest less.
    - May consequently appear effortlessly talented, naturally gifted, or "just better".

2. **Moderately negative proxy agents**

    - Experience steepest marginal returns on investment.
    - Invest more relative to peers.
    - May consequently appear obsessive, as they are overcompensating, or unusually insistent on demonstrating their ability. 

3. **Low proxy agents**

    - Occupy the saturated lower tail of the reward function.
    - Experience negligible marginal returns on additional investment.
    - Disengage.
    - May consequently appear lazy, entitled, or unmotivated.

The scatter plot illustrates the effects of evaluative noise on realised investment outcomes. The noise term represents contextual factors in evaluators' judgements that are unrelated to the agent's investment or proxy value - the judge who gives lighter sentences right after lunch vs. right before, the boss who received good news that morning and approves a raise request they would've normally declined, etc.

The optimal investment curve represents the expected relationship between proxy and optimal investment, and individual observations deviate from this relationship under noisy evaluation. Two categories of agents emerge:

- **Lucky Agents**: those whose realised outcomes exceed what their investment would ordinarily warrant under noiseless evaluation.
- **Unlucky Agents**: those whose realised outcomes fall below what their investment would ordinarily warrant under noiseless evaluation. 

The equal-reward contours make the consequences of evaluative noise explicit. Each contour represent pairs $(P, I)$ that produce the same perceived value, and therefore the same social reward, under noiseless evaluation. Observations below the expected optimal investment represent agents who, owing to favourable evaluative noise, achieve their optimal reward despite investing less than would otherwise be required. Observations above the curve represent agents who must invest more than their expected optimum to achieve what would've been the optimal reward under noiseless evaluation. Vertical displacement moves agents to different equal-reward contours, representing a difference in the social reward associated with the realised outcome. Upward displacement corresponds to higher reward; downward displacement corresponds to a lower reward. 

Notice that any individual equal-reward contour is not necessarily defined over the entire range of proxy values. For sufficiently advantaged agents, some reward levels are already below what they can be expected to obtain without investing anything at all. Attaining those reward levels would require actively deteriorating their own prospects (negative investment), which is outside the model's strategy space. This illustrates that the minimum expected reward available to an advantaged agent can exceed the reward that a disadvantaged agent must invest substantially to obtain. 

## 4. Asymmetrical Sacrifice and Unjustifiable Effort

Evaluating social arrangements or subcultures by whether they are "viable" (whether some agents eventually persist, gain entry, or achieve recognition) misses the central normative distortion of proxy advantage. A system can remain technically "viable" while imposing radically unequal cultivation costs and sacrifices across proxy positions. 

To see this, trace the equal-reward contour corresponding to the reward obtained by an agent with proxy $P = 5.0$ acting normally (i.e., choosing its utility-maximising investment $I^*{(5)}$) 

![Equal-reward contour for P=5 optimal reward with P=-5 marked on the line](images/P-5-Optimal.png)

Figure 2: Equal-reward contour corresponding to a $P=5$ agent's reward when acting normally under a single linear evaluator ($\alpha = 1.0$, $\beta = 2.0$, $c = 0.1$, $\gamma = 0.5$).

Under a single linear evaluator ($\alpha = 1.0$, $\beta = 2.0$, $c = 0.1$, $\gamma = 0.5$, zero noise):

- The $P = 5.0$ agent chooses $I^*(5) \approx 0.1066$ and receives an expected reward of $R \approx 0.9965$.
- To attain the exact same reward level $R \approx 0.9965$ at $P = - 5.0$, an agent must invest $I_R(-5) \approx 28.3721$, more than **266** times the investment by the $P=5.0$ agent $(28.3721/0.1066 \approx 266.07)$.
- A rational $P = - 5.0$ agent optimising under these conditions chooses $I^*(-5) \approx 0.3565$ and receives a reward of just $R \approx 0.0218$, because the convex cost $\frac{c}{2} I^2$ and diminishing trait returns $I^\gamma$ make matching the expected $P = 5.0$ reward level prohibitively costly. 

| Metric | $P = 5.0$ (Reference) | $P = -5.0$ (Equilibrium) | $P = -5.0$ (On $R \approx 0.9965$ Contour) |
| :--- | :--- | :--- | :--- |
| **Investment (I)** | $I^*(5) \approx 0.1066$ | $I^*(-5) \approx 0.3565$ | $I_R(-5) \approx 28.3721$ |
| **Social Reward (R)** | $\sim 0.9965$ | $\sim 0.0218$ | $\sim 0.9965$ |
| **Effort Relative to $I^*(5)$** | $1.00\times$ | $3.34\times$ | $266.07\times$ |

Equilibrium investment $I^\*(P)$ is non-monotonic: a deeply disadvantaged agent agent in the saturated lower tail may invest less than a more advantaged peer rather than more. However, holding trait investment fixed at a higher-proxy agent's equilibrium optimum $I^\*(P_2)$ isolates the direct evaluative penalty of a lower proxy $P_1 < P_2$.

For the single linear evaluator ($\alpha = 1.0$, $\beta = 2.0$, $c = 0.1$, $\gamma = 0.5$, zero noise), an agent at $P_2 = 5.0$ invests $I^\*(5) \approx 0.1066$ and obtains $R(5.0, I^\*(5.0)) \approx 0.9965$. An agent at $P_1 = -5.0$ who exerts the exact same effort $I^\*(5) \approx 0.1066$ receives:

$$R(-5.0, I^*(5.0)) = \frac{1}{1 + e^{(-[1.0(-5.0) + 2.0(0.1066)^{0.5}])}} \approx 0.0218$$ 

Matching the $P_2 = 5.0$ agent's effort yields roughly $0.0218$ in reward - an iota of the roughly $0.9965$ the $P_2 = 5.0$ agent can expect. This demonstrates that unequal outcomes can (and are expected to) occur at equal effort because of the proxy term $\alpha P$.

**Proposition 2: Strict Monotonicity of Equal-Effort Reward in Proxy**

Under a single linear evaluator with $\alpha, \beta > 0$, trait production $T(I) = I^\gamma$ with $\gamma > 0$, and sigmoid reward function $R(x) = \frac{1}{1 + e^{-x}}$, for any two proxy values $P_1 < P_2$:

$$R(P_{1}, I^\*(P_{2})) < R(P_{2}, I^\*(P_{2}))$$

(under noiseless evaluation, or in expectation under zero-mean evaluation noise $\varepsilon$)

Proof:

Fix the trait investment of the $P_1$ and $P_2$ agents at $\overline{I} = I^*(P_{2}) \geq 0$, which yields a fixed trait output $T(\overline{I}) = \overline{I}^{\gamma} \geq 0$. Since $\alpha > 0$ and $P_1 < P_2$, multiplying by $\alpha$ preserves the strict inequality:

$$\alpha P_1 < \alpha P_2$$

Adding the identical term $\beta T(\overline{I})$ to both sides gives the corresponding evaluator scores under noiseless evaluation:

$$x_1 = \alpha P_1  + \beta T(\overline{I}) < \alpha P_2  + \beta T(\overline{I}) = x_2$$

**Lemma: $R(x) =  \frac{1}{1 + e^{-x}}$ is strictly increasing on ℝ**

proof: 

$$R'(x) = \frac{e^{-x}}{(1 + e^{-x})^2} > 0, \qquad \forall x \in ℝ$$

$R$ applied to $x_1 < x_2$ therefore yields:

$$R(x_1) < R(x_2) \Leftrightarrow \large R(P_{1}, I^\*(P_{2})) < R(P_{2}, I^\*(P_{2}))$$

Under noisy evaluation with $\varepsilon \sim \mathcal{N}(0, \sigma^2)$, for every realisation of $\varepsilon$ we have $x_1 + \varepsilon < x_2 + \varepsilon$, hence $R(x_1 + \varepsilon) < R(x_2 + \varepsilon)$. Taking expectations over epsilon preserves the strict inequality. 

These observations exposes three flaws in treating mere viability or survival as normatively adequate:

1. **Asymmetry of Effort or Sacrifice:** The $P = 5.0$ agent reaches near maximal reward $(0.9965)$ through relatively minor investment $(0.1066)$. Reaching the same tier at $P = -5.0$ requires extraordinary, sustained over-investment and personal sacrifice $(28.3721)$, far beyond what rational, utility-maximising agents at $P = - 5.0$ actually choose $(0.3565)$. Pointing to a rare agent ("I see them all the time" doesn't make them not rare; rare is a measure in odds and proportions) who clears that bar treats extreme self-sacrifice as if it were a neutral baseline.

2. **Unequal Returns to Equal Effort:** Even when a disadvantaged agent matches the exact investment level of an advantaged peer ($I = I^*(P_2)$ for $P_1 < P_2$), the lower proxy depresses the resulting reward. In general, then, lower outcomes cannot be proof of insufficient effort or character deficit. 

3. **Insufficiency of Enclave or Subcultural Existence:** The mere existence of a favourable subculture or alternative space does not establish parity if discovery, entry, and integration carry heavy friction. Even when spaces exist in principle where a proxy is less penalised, better received, or overtly coveted, asymmetric search and transition costs leave disadvantaged agents paying a hefty tax just to reach an equivalent position as another agent who very likely will just so happen to be in a favourable environment through no effort of their own.

Consequently, when an agent or group at low $P$ fails to match the standing of a $\text{high-}P$ peer, or does so only through extreme exertion, the outcome reflects structural evaluation and cost asymmetry rather than a lack of merit or moral worth. 

## 5. Impression Management 

Up to this point, the model treats an agent's proxy $P$ as fixed at the moment of evaluation. As noted in Section 2, however, evaluative rewards depend on the _perceived_ proxy value rather than any intrinsic reality behind it. When agent's realise that evaluators reward $P$ independently of the latent internal trait $T(I)$, proxy $P$ itself becomes a strategic margin of investment. 

If an agent can alter their perceived proxy value from $P$ to $P + \Delta P$ at some management or signalling cost $C_P(\Delta P)$, their optimisation problem expands from choosing $I$ alone to jointly choosing $(I, \Delta P)$:

$$U(I, \Delta P) = R(\alpha (P + \Delta P) + \beta T(I) + \varepsilon) - C(I) - C_P(\Delta P)$$

1. **Asymmetric Incentives to Manage Proxies:** Just as marginal returns to trait investment vary sharply across the sigmoid, marginal returns to proxy management $\frac{\partial R}{\partial \Delta P} = \alpha R'(x)$ depend on the agent's starting proxy position. Agents sitting in steep or disadvantaged regions face intense structural pressure to manage, disguise, or augment their perceived proxy simply to avoid being written off in the lower tail, whereas already advantaged enjoy high baseline perception without needing to actively curate or defend their standing.

2. **Crowding Out of Latent Trait Cultivation:** Empirically, disadvantaged agents frequently invest _more_ in genuine trait cultivation than their advantaged peers (matching the model's prediction in the moderately negative proxy regime). However, even if critics assume a worst-case scenario where proxy management _does_ crowd out latent trait cultivation, attributing that outcome to a moral deficit remains unjust because the underlying incentives are asymmetric. Condemning an agent for managing or concealing a stigmatised trait under persistent structural pressure, while crediting an advantaged peer with superior integrity for abstaining when they had no reason to engage in it in the first place, mistakes architectural asymmetry for a difference in character.   

3. **Character Attribution Fallacy:** More generally, observers frequently treat conspicuous proxy management (such as credentialism, status signalling, or strategic manipulation/concealment of disadvantaged traits) as evidence of superficiality, inauthenticity, or poor moral character. Within a metacontext that heavily weights observable proxies, however, asymmetric proxy management is an endogenous response to differential evaluative pressure rather than an independent measure of virtue.

## 6. Interventions

The aim is to neutralise P-dependence in $I^\*$ ($\frac{\partial I^\*}{\partial P} = 0$).

### 6.1 Why Naive Preference Pluralism Alone Fails

![Plural linear evaluators with random encounters](images/Plural-Linear-Random.png)

Figure 3: $\alpha_i \sim \mathcal{N}(0, 3)$, $\beta_i = 2.0$, $N = 50$, noise $\sigma^2 = 0.1$ 

The first thing I tried was diversifying evaluator preferences by introducing evaluators who favour $\text{low-}P$ agents ($\alpha_i < 0$) alongside those who favour $\text{high-}P$ agents ($\alpha_i > 0$), having agents encounter these evaluators randomly ($w_i = 1/N$ to start), and then maximising:

$$𝔼[U(I, P)] = \sum_{i=1}^{N} w_i R(\alpha_i P + \beta_i T(I)) - C(I)$$

In a non-linear reward environment, however, balancing opposing biases under random encounter produces polarisation rather than neutrality.

Two regimes emerge:

- **Moderate $|P|$ agents:** Near the centre of the proxy distribution, agents face evaluators across the full spectrum of $\alpha_i$, including a substantial mass for whom $\alpha_i P \approx 0$. These evaluators remain on or near the steepest part of the sigmoid reward function, so small increases in $T(I)$ still produce meaningful marginal reward $(R'(x) \gg 0)$. Because their outcomes remain responsive to effort across a non-trivial share of encounters, these agents continue to invest substantially. 

- **Extreme $|P|$ agents:** At large $|P|$, agents sit in the saturated upper tail for sympathetic evaluators ($R'(x) \rightarrow 0$) and the saturated lower tail for hostile evaluators ($R'(x) \rightarrow 0$). I.e., their environment is composed only of zealots and bigots. Because neither group updates its evaluation in response to $T(I)$, expected marginal reward collapses and optimal investment falls toward zero ($I^*(P) \rightarrow 0$).

### 6.2 Architectural Routing

I suspect that some of the problem arises because of how preference itself is represented in the linear evaluator case. Under $x_i = \alpha_i P + \beta_i T(I)$, a $P_1$ agent with $P_2 > P_1 > 0$ is always disadvantaged relative to the $P_2$ agent when $\alpha > 0$ (i.e., in the regime that favours them both) and there's nothing the $P_1$ agent can do about that except work harder. In other words, if your proxy value isn't extreme, you are strictly worse off than an agent whose proxy value is extreme. I hypothesise that a more realistic way to model diverse tastes is an ideal-point formulation, where each evaluator $i$ has a preferred proxy value $\mu_i$ and penalises deviations from it. 

We arrive at the functional form for this proxy penalty via three considerations:

1. The simplest ideal-point penalty is $-\alpha |P - \mu_i|$. While it captures distance from an ideal, it imposes a constant marginal penalty even for negligible deviations from $\mu_i$. In reality, we wouldn't expect evaluators to treat a tiny departure from their ideal with the same strictness as a large one. Most people probably have some "cloud" or tolerance band of minimal penalty around what they prefer.

2. Introducing a deadzone (zero penalty inside some radius $\delta$, linear penalty outside) creates that tolerance band. But it also has sharp kinks at $P = \mu_i \pm \delta$. This also isn't quite consistent with my intuition about how people engage with their preferences and it also complicates analysis and optimisation.

3. To combine a flat, forgiving region around $\mu_i$ with continuity and smoothness everywhere, we generalise to a scaled power penalty:

$$-\alpha \left\vert \frac{P-\mu_i}{\delta} \right\vert ^ k$$

where:

- $\mu_i$ is evaluator $i\text{'s}$ ideal proxy value.
- $\delta > 0$ sets the width of the low-penalty cloud around $\mu_i$.
- $k$ controls the sharpness of the transition: values $k > 0$ give a flatter, more forgiving plateau near $\mu_i$, since $|(P-\mu_i)/\delta| < 1$ shrinks when raised to a higher power, and penalises $P$ when further from $\mu_i$ ($|(P-\mu_i)/\delta| > 1$ grows when raised to a higher power).
- $\alpha \geq 0$ scales the overall strength of the proxy penalty.  

With this proxy term, the evaluator scores agents as:

$$x_i = -\alpha_i \left\vert \frac{P-\mu_i}{\delta} \right\vert ^ k + \beta_i T(I) + \varepsilon_i$$

To capture structural skew in both _which_ ideal points exist and _how forgiving_ evaluators are around them, the ideal-point model adds two population-level considerations:

1. **Skewed ideal point $\mu_i$ distribution:** Rather than spacing ideal points uniformly in $[P_\text{min}, P_\text{max}]$, I concentrate more evaluators toward higher proxy values:

$$\mu_{i} = P_\text{min} + (P_\text{max} - P_\text{min}) u_{i} ^ \text{skew power}, \qquad u_{i} \sim \mathcal{U}(0,1)$$ 

with a $$\text{skew power}< 1$$. In the metacontext, this means the centre of gravity of evaluator's ideal tastes sits above the midpoint. 

2. **$\mu_i$ dependent tolerance widths $\delta(\mu_i)$:** Evaluators also differ in how wide their tolerance cloud is. Evaluators with lower ideal points $\mu_i$ are probably more tolerant (wider tolerance clouds), while evaluator's with higher ideal points are less tolerant (narrower tolerance clouds):

$$\text{frac}(\mu_i) = \text{clip}\left( \frac{\mu_\text{max} - \mu_i}{\mu_\text{max} - \mu_\text{min}}, 0, 1 \right), \qquad \delta(\mu_i) = \delta_\text{min} + (\delta_\text{max} - \delta_\text{min})\text{frac}(\mu_i)$$

**Proposition 3: Necessary and Sufficient Condition for Effort Neutrality** 

Consider a metacontext with $N$ evaluators and encounter weights $w_i \geq 0 (\sum_{i=1}^{N} w_i = 1)$. Let each evaluator's noiseless evaluation score be:

$$x_i(P, I) = g_i(P) + \beta_i T(I)$$

where $g_i(P)$ is the proxy term (linear or ideal point), $\beta_i > 0$, $T(I) = I^\gamma (0 < \gamma < 1)$, $C(I) = \frac{c}{2} I^2 (c > 0)$, and $R(x) = \frac{1}{1 + e^{-x}}$.

$$\frac{\partial I^\*}{\partial P} = 0 \Leftrightarrow \frac{\partial}{\partial P} \sum_{i=1}^{N} w_i \beta_i R'(x_i)T'(I) = 0$$

To satisfy $\frac{\partial}{\partial P} \sum_{i=1}^{N} w_i \beta_i R'(P, I)T'(I) = 0$ without modifying evaluator preferences ($g_i(P), \beta_i$), the reward function ($R$), or making trait cultivation $(T(I))$ proxy-dependent, the only remaining degree of freedom is the encounter weight $w_i$. With $w_i(P)$, softmax architectural routing can adjust exposure across evaluators so that curvature in the optimal investment with respect to proxy is neutralised:

$$w_i(P) = \frac{\pi_i e^{\tau g_i(P)}}{\sum_{j=1}^{N} \pi_j e^{\tau g_j(P)}}$$

where $\pi_i \geq 0$ ($\sum_{i=1}^{N} \pi_i = 1$) is the base encounter weight for evaluator $i$ before any routing enters the picture.  

![Plural ideal-point evaluators with affinity routing](images/plural-ideal-affinity.png)

figure 4: $50$ evaluators, $\alpha = 1.5$, $\beta = 2.0$, $k = 4.0$, $\tau = 2.0$, $\pi_i = 1/50$

## 7. Improvements 

**Asymmetric tolerance bands $(\delta_\text{below}, \delta_\text{above})$:** Replace the single scalar $\delta(\mu_i)$ in the ideal-point proxy term with directional tolerances so evaluators can forgive overshooting more than undershooting (or vice versa). In particular, $\text{high-}\mu$ evaluators would possess a wide upper tolerance (very accepting of proxies above $\mu_i$) but a narrow lower tolerance (intolerant of proxies below $\mu_i$).
