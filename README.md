# Proxy Advantage and Effort
Metacontextual reliance on observable proxies that have no necessary bearing on the latent internal trait they're meant to approximate incentivises those with more proxy to invest less in the latent internal trait. 

## 1. Motivation

When agent's experience worse outcomes they're often assumed to have insufficient merit or some moral deficiency that justifies the failure, i.e., they earned it. This relies on the erroneous assumptions that agent's can expect the same return on investment per opportunity afforded to them and that they had they're afforded the same opportunities. In reality, agent's can expect differential evaluations based on traits that have no necessary bearing on the outcome and cannot normatively justify the disadvantage. Not only does this fact show that the overarching inference from outcome to merit is fallacious, it has the further consequence of showing that the exact opposite relationship might be true; that those with better outcomes have _less_ of the latent internal trait that the metacontext insists justifies the reward. 

## 2. Model

Agents are instances of an Agent class parameterised by $$(P, c, \gamma)$$ and choose a level of investment $$I \geq 0$$ into a latent internal trait to maximise expected utility given these parameters and the metacontextual space of evaluators. Latent trait production exhibits diminishing returns:

$$T(I) = I^{\gamma}

and:

- $$P$$ (proxy value) denotes the proxy as it enters the evaluator's perception.
- $$c \gt 0$$ (investment cost) determines the agent's convex cost of cultivating the internal trait.
- $$\quad 0 \lt \gamma \lt 1.$$ determines the how fast trait production saturates
