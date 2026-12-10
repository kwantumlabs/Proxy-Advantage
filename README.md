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
- $$c \gt 0$$ (investment cost) determining the agent's convex cost of cultivating the internal trait.
- $$0 \lt \gamma \lt 1$$ determining the how fast trait production saturates. 

Evaluators are instances of an Evaluator class parameterised by $$(\alpha, \beta)$$ where:

- $$\alpha$$ controls the weight they place on the proxy.
- $$\beta$$ controls the weight they place on the latent trait.

Evaluators' evaluations are given by a noisy linear combination of the proxy value $$P$$ and the trait value $$T$$:

$$x = \alpha P + \beta T(I) + \varepsilon$$

where $$\varepsilon \sim \mathcal{N}(0, \sigma^2)$$ represents the evaluation noise. 

Two scenarios are considered in the simulation:

- Perfect evaluation ($$\sigma^2 = 0$$), which gives the agent's expected optimal investment in the trait
- Noisy evaluation ($$\sigma^2 \gt 0$$)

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

**Proposition: The relationship between optimal investment and proxy value given a single evaluator**

if $$\alpha, \beta, c > 0$$ under perfect evaluation, then

$$x < 0 \Leftrightarrow \large \frac{\partial I^*}{\partial P} > 0,$$

$$x = 0 \Leftrightarrow \large \frac{\partial I^*}{\partial P} = 0,$$

and

$$x > 0 \Leftrightarrow \large \frac{\partial I^*}{\partial P} < 0.$$


**Corollary 1: Peak effort occurs at a negative proxy value**

Proof:

$$
\large \frac{\partial I\^\*}{\partial P} = 0 
\implies 
x = \alpha P_{\text{peak}} + \beta T(I_{\text{peak}}\^\*) = 0
$$

$$\implies P_{\text{peak}} = - \frac{\beta T(I_{\text{peak}}^*)}{\alpha}.$$

And since $$I, \gamma > 0$$

$$T(I_{\text{peak}}\^\*) = {I_{\text{peak}}\^\*}^\gamma > 0,$$

it follows that

$$P_{\text{peak}} < 0$$


**Corollary 2: Proxy-advantaged agents are disincentivised from investing because of their already favourable evaluation**

Proof:

For $$\alpha, \beta > 0,$$ any agent $$P \geq 0$$ has

$$x = \alpha P + \beta {I^*}^\gamma > 0$$

and by the proposition

$$\large \frac{\partial I^*}{\partial P} < 0$$

Thus optimal investment decreases with proxy value or all agents who _aren't disadvantaged_ by their proxy. 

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

This gap exposes two flaws in treating mere viability or survival as normatively adequate:

1. **Asymmetry of Effort or Sacrifice:** The $P = 5.0$ agent reaches near maximal reward $(0.9965)$ through relatively minor investment $(0.1066)$. Reaching the same tier at $P = -5.0$ requires extraordinary, sustained over-investment and personal sacrifice $(28.3721)$, far beyond what rational, utility-maximising agents at $P = - 5.0$ actually choose $(0.3565)$. Pointing to a rare agent ("I see them all the time" doesn't make them not rare; rare is measure of odds and proportions) who clears that bar treats extreme self-sacrifice as if it were a neutral baseline.

2. **Insufficiency of Enclave or Subcultural Existence:** The mere existence of a favourable subculture or alternative space does not establish parity if discovery, entry, and integration carry heavy friction. Even when spaces exist in principle where a proxy is less penalised, better received, or overtly coveted, asymmetric search and transition costs leave disadvantaged agents paying a hefty tax just to reach an equivalent position as another agent who very likely will just so happen to be in a favourable environment through no effort of their own.








# Improvements

random sampling of mus so as not to hardcode in or out the boundaries

upper tolerance of higher mus with lower intolerance
