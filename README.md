# Proxy Advantage and Effort Allocation
Metacontextual reliance on observable proxies that have no necessary bearing on the latent internal trait they're meant to approximate incentivises those with more proxy to invest less in the latent internal trait. 

## 1. Overview

When agents experience worse outcomes they're often assumed to have insufficient merit or some moral deficiency that justifies the failure, i.e., they deserve it. This relies on the erroneous assumptions that agent's can expect the same return on investment per opportunity afforded to them and that they had they're afforded the same opportunities. In reality, agent's can expect differential evaluations based on traits that have no necessary bearing on the outcome and cannot normatively justify the disadvantage. Not only does this fact show that the overarching inference from outcome to merit/deficiency is fallacious, it has the further consequence of showing that the exact opposite relationship might be true; that those with better outcomes have *less* of the latent internal trait that the metacontext insists justifies the reward. 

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

# Results

![curve of optimal investment vs proxy value](images/Proxy-Advantage-2.png)
Figure 1: simulation for $$300$$ agents with proxy values linearly spaced in $$[-6,6]$$, $$c = 0.1$$, $$\gamma = 0.5$$, 1 evaluator with $$\alpha = 1.0$$ and $$\beta = 2.0$$, $$\sigma^2 = 0.1$$.

The simulation produces:

- A curve representing the expected optimal investment $$I^* (P)$$.
- A noisy scatter of realised optimal investments under noisy evaluation.
- equal-reward lines, all points on which have equal $$r = \frac{1}{1 + e^{-x}}$$

**Proposition: The relationship between optimal investment and proxy value given a single evaluator**

if $$\alpha, \beta, I > 0$$, then

$$ x < 0, \large \frac{\partial I^*}{\partial P} > 0 $$,

$$ x = 0, \large \frac{\partial I^*}{\partial P} = 0 $$,

and

$$ x > 0, \large \frac{\partial I^*}{\partial P} < 0 $$.

