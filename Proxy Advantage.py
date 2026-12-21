#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Sep 30 15:04:09 2026

@author: ntsikamajozi
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize_scalar

"""

Agent
    - P
    - c
    
    - trait = I**gamma (really only need it to be (strictly) concave)
    - reward = 1/(1-np.exp(-x)) (x is evaluator score)
    - cost = c/2 * I**2
    
    - chooses I* to maximise utility under evaluation

"""

class Agent:
    
    def __init__(self, P ,c, gamma = 0.5):
        
        self.P = P
        self.c = c
        self.gamma = gamma
    
    def trait(self, I):
        """trait cultivation has diminishing marginal returns"""
        
        return I ** self.gamma
    
    def cost(self, I, evaluator = None):
        """Optional context-specfic costs of trait cultivation"""
        
        c_eff = self.c if evaluator is None else self.c * evaluator.cost_multiplier
        
        return (c_eff / 2) * (I ** 2)
    
    def utility(self, I, metacontext, noises = None):
            
        if noises is None:
            
            noises = np.zeros(len(metacontext.evaluators))
        
        weights = metacontext.get_weights(self.P)
        agg_utility = 0
        
        for evaluator, weight, noise in zip(metacontext.evaluators, weights, noises):
            
            reward = evaluator.reward(self.P, self.trait(I), noise)
            cost = self.cost(I, evaluator)
            
            agg_utility += weight * (reward - cost)
        
        return agg_utility
    
    def optimal_response(self, metacontext, noise = None):
        
        def objective(I):
            
            u = -self.utility(I, metacontext, noise)
            return u
            
        res = minimize_scalar(objective, bounds = (0, 20), method = 'bounded')
        
        if not res.success:
            
            raise RuntimeError("Optimisation failed")
            
        return res.x
    
"""

Evaluator
    - alpha
    - beta
    
    - reward: R_i (P, T) = 1/(1 + np.exp(-(alpha*P + beta*T + noise)))
    
"""

class Evaluator:
    
    def __init__(
            self, 
            alpha, 
            beta,
            mu = 0.0,
            delta = 1.5,
            k = 4,
            mode = "ideal_point",
            cost_multiplier = 1.0
    ):
        
        self.a = alpha
        self.b = beta
        self.mu = mu
        self.delta = delta
        self.k = k
        self.mode = mode
        self.cost_multiplier = cost_multiplier
        
        
    def proxy_term(self, proxy):
        
        if self.mode == "linear":
        
            return self.a * proxy
        
        elif self.mode == "ideal_point":
            """
            Penalty ~0 within tolerance cloud delta
            climbs smoothly outside delta
            """
            
            return -self.a * (np.abs((proxy-self.mu)/self.delta) ** self.k) 
        
        else:
            
            raise ValueError(f"Unknown evaluation mode: {self.mode}")
        
    def evaluation(self, proxy, trait, noise = 0.0):
            
        return self.proxy_term(proxy) + self.b * trait + noise
        
    def reward(self, proxy, trait, noise = 0.0):
        """social reward saturates forwards and backwards"""
        
        evaluation = self.evaluation(proxy, trait, noise)
        
        return 1/(1+np.exp(-evaluation))
    
"""

Metacontext
    - collects evaluators
    - routing
    - routing weight
    - flat weighting

"""

class Metacontext:
    
    def __init__(self, evaluators, weights = None, routing = "flat", tau = 1.0):
        
        self.evaluators = evaluators
        self.routing = routing
        self.tau = tau
        
        if weights is None:
            """equally weight evaluators by default"""
            
            self.flat_weights = np.ones(len(evaluators)) / len(evaluators)
            
        else:
            """make weights relative, i.e., equal to 1"""
            
            w = np.asarray(weights, dtype = float)
            self.flat_weights = w / w.sum()
            
            
    def get_weights(self, proxy):
        """
        Computes evaluator encounter probabilities w_i(P)
        - 'flat': fixed baseline weights
        - 'affinity': routes agents towards evaluators with highest proxy affinity
        """
        
        if self.routing == 'flat':
            
            return self.flat_weights
        
        proxy_terms = np.array([ev.proxy_term(proxy) for ev in self.evaluators])
        
        if self.routing == 'affinity':
            """
            models user siloing / affinity matching
            """
            
            exponent = self.tau * proxy_terms
            
        else:
            
            raise ValueError(f"Unknown routing mode: {self.routing}")
            
        exponent = exponent - np.max(exponent)
        
        raw_w = self.flat_weights * np.exp(exponent)
        
        return raw_w/raw_w.sum()
        
        
def variable_tolerance(
        mu, 
        delta_min = 0.8, 
        delta_max = 3.0, 
        mu_min = -6.0, 
        mu_max = 6.0
    ):
    
    """
    maps lower mu to wider tolerance clouds delta(mu)
    linearly interpolates from delta_max at mu_min to delta_min at mu_max
    """
            
    frac = (mu_max - mu) / (mu_max - mu_min)
    
    return delta_min + (delta_max - delta_min) * np.clip(frac, 0.0, 1.0)

def skewed_mus(p_min=-6.0, p_max=6.0, n = 50, skew_power=0.55):
    """
    Concentrates evaluator ideal points mu toward higher values when skew_power < 1.
    """
    u = np.random.uniform(0,1,n)
    skewed = u ** skew_power
    return p_min + (p_max - p_min) * skewed

def run_sim(
        proxy_range, 
        metacontext,
        noise_variance = 0.0, 
        c = 0.1, 
        gamma = 0.5
    ):
    
    results = []
    num_evaluators = len(metacontext.evaluators)
    
    for p in proxy_range:
        
        noises = (
            np.random.normal(0, np.sqrt(noise_variance), size = num_evaluators)
            if noise_variance > 0
            else np.zeros(num_evaluators)
        )
        agent = Agent(p,c,gamma)
        
        I_star = agent.optimal_response(metacontext, noises)
    
        results.append(I_star)
        
    return np.array(results)

def contour(reward, proxy, alpha = 1.0, beta = 2.0, gamma = 0.5):

    investments = []    
    
    for s in reward:
        
        inside = (np.log(s/(1-s)) - alpha*proxy)/beta
        
        investment = np.where(inside >= 0, np.maximum(0.0, inside**(1/gamma)), np.nan)
        investments.append(investment)
        
    return investments

def equal_reward_as_target(proxies, evaluator, c = 0.1, gamma = 0.5, p_ref = 5.0, p_target = -5.0):
    
    # 1. Reward for agent at p_ref picking I*(p_ref)
    
    agent_ref = Agent(P=p_ref, c=c, gamma=gamma)
    i_star_ref = agent_ref.optimal_response(Metacontext([evaluator]))
    t_star_ref = agent_ref.trait(i_star_ref)
    r_ref = evaluator.reward(p_ref, t_star_ref, noise = 0.0)
    
    # Equal reward curve for r_ref
    
    if evaluator.mode == 'linear':
        
        inside = (i_star_ref ** gamma) + (evaluator.a * (p_ref - proxies)) / evaluator.b
        r_eq_curve = np.where(inside >= 0.0, np.maximum(0.0, inside) ** (1.0 / gamma), np.nan)

        inside_target = (i_star_ref ** gamma) + (evaluator.a * (p_ref - p_target)) / evaluator.b
        i_target = (
            float(np.maximum(0.0, inside_target) ** (1.0 / gamma))
            if inside_target >= 0.0
            else np.nan
        )
        
    else:
        
        raise ValueError("this closed-form expression assumes evaluator.mode = 'linear.'") 
    
    # What an agent at p_target chooses normally: I*(p_target)
    
    agent_target = Agent(P=p_target, c=c, gamma=gamma)
    i_star_target = agent_target.optimal_response(Metacontext([evaluator]))
    r_target_actual = evaluator.reward(p_target, agent_target.trait(i_star_target), noise = 0.0)
    
    
    return {
        "proxies": proxies,
        "r_eq_curve": r_eq_curve,
        "p_ref": p_ref,
        "i_star_ref": float(i_star_ref),
        "r_ref": float(r_ref),
        "p_target": p_target,
        "i_target": i_target,
        "i_star_target": float(i_star_target),
        "r_target_actual": float(r_target_actual)
    }
  
if __name__ == "__main__":
    
    proxies = np.linspace(-6,6,300)
    
    # optimal investment curve for ideal_point evaluators and affinity routing
    plural_affinity_optimal = True
    
    # optimal investment curve for single linear evaluator
    single_linear_optimal = False
    
    # Optimal investment curve for multiple linear evaluators and flat routing
    plural_linear_optimal = False
    
    # equal-reward contours for single linear evaluator
    single_linear_contours = True
    
    # equal-reward contour for target agent under single linear evaluator
    equal_reward_as_ref = False
    
    if plural_affinity_optimal:
        
        mus = skewed_mus(-6, 6, 50)
        
        evaluators_1 = [
            Evaluator(
                alpha = 1.5,
                beta = 2.0,
                mu = m,
                delta = variable_tolerance(m, delta_min = 0.7, delta_max = 2.5),
                k = 4,
                mode = "ideal_point"
            )
            for m in mus
        ]
        
        mc_affinity = Metacontext(evaluators_1, routing = 'affinity', tau = 2.0)
        
        i_affinity = run_sim(proxies, mc_affinity)
        i_affinity_noise = run_sim(proxies, mc_affinity, noise_variance = 0.1)
        
        plt.scatter(proxies, i_affinity_noise, s = 7, alpha = 0.6, label = "Agents (under noisy evaluation)")
        plt.plot(proxies, i_affinity, label = 'Affinity routing ($w_i(P)$)', color = 'black', linewidth = 1.4)
    
        plt.title("Plural Ideal-Point Evaluators With Affinity Routing")
        
        plt.ylim(0,2)
        
        plt.legend()
        
    if single_linear_optimal:
        
        evaluators_2 = [Evaluator(1, 2, mode = 'linear')]
        
        mc_linear = Metacontext(evaluators_2, routing = 'flat')
        
        i_linear_noise = run_sim(proxies, mc_linear, noise_variance = 0.1)
        i_linear = run_sim(proxies, mc_linear)
        
        plt.scatter(proxies, i_linear_noise, s = 7, alpha = 0.6, label = "Agents (under noisy evaluation)")
        plt.plot(proxies, i_linear, color = 'black', linewidth = 1.4, label = "Expected Optimal Investment")
    
        plt.title("Optimal Investment Under A Single Linear Evaluator")
        
        plt.ylim(0,2)
        
        plt.legend()
        
    if plural_linear_optimal:
        
        alphas = np.random.normal(0, np.sqrt(3), size = 50)
        evaluators_2 = [
            Evaluator(
                alpha = a,
                beta = 2.0,
                mode = 'linear'
                )
            for a in alphas
        ]
        
        mc_linear = Metacontext(evaluators_2, routing = 'flat')
        
        i_linear_noise = run_sim(proxies, mc_linear, noise_variance = 0.1)
        i_linear = run_sim(proxies, mc_linear)
        
        plt.scatter(proxies, i_linear_noise, s = 7, alpha = 0.6, label = "Agents (under noisy evaluation)")
        plt.plot(proxies, i_linear, color = 'black', linewidth = 1.4, label = "Expected Optimal Investment")
    
        plt.title("Plural Linear Evaluators With Random Encounters")
        
        plt.ylim(0,2)
        
        plt.legend()

    if single_linear_contours:
        
        frewards = np.linspace(-6, 8, 20)
        rewards = 1/(1+np.exp(-frewards))
        
        contours = contour(rewards, proxies)
        
        for i, line in enumerate(contours):
            
            plt.plot(proxies, line, color = 'black', linewidth = 0.4, ls= '--', label = "Equal-reward contours" if i == 0 else None)
            
        plt.ylim(0,2)

        plt.legend(loc = 'best', bbox_to_anchor = (1, 1))
        
    if equal_reward_as_ref: 
        
        out = equal_reward_as_target(proxies, Evaluator(1, 2, mode = 'linear'))
        print(f"P = {out['p_ref']:.1f} optimal investment I*(5): {out['i_star_ref']:.4f}")
        print(f"P = {out['p_ref']:.1f} baseline reward R:         {out['r_ref']:.4f}")
        print(f"P = {out['p_target']:.1f} required investment I_R(-5): {out['i_target']:.4f}")
        print(f"Ratio I_R(-5) / I*(5):                       {out['i_target'] / out['i_star_ref']:.2f}x")
        print(f"P = {out['p_target']:.1f} actual optimal I*(-5):    {out['i_star_target']:.4f}")
        print(f"P = {out['p_target']:.1f} actual reward at I*(-5):  {out['r_target_actual']:.4f}")
        
        plt.plot(out['proxies'], out['r_eq_curve'], color = 'black', ls = '--', linewidth = 1.5, label = f"Equal-reward contour, R = {out['r_ref']:.3f}")
        
        # dot at p_ref optimal investment
        plt.scatter(out['p_ref'], out['i_star_ref'], color = 'blue', zorder = 2, marker = 'X', s = 80, label = f"$P = 5$ optimal investment ($I^*(5)$ = {out['i_star_ref']:.3f})")
        
        # dot at p_target with equal reward as p_ref optimal
        plt.scatter(out['p_target'], out['i_target'], color = 'red', zorder = 3, marker = 'X', s = 80, label = f"$P = -5$ equal reward investment ($I_R(-5)$ = {out['i_target']:.3f})")
    
        plt.title(f"Equal Reward Contour for P={out['p_ref']} Optimal")
        
        plt.ylim(0, np.nanmax(out['r_eq_curve']) * 1.05)
        
        plt.legend()

    
    plt.grid(alpha = 0.25)
    plt.xlabel("Proxy Value($P$)")
    plt.ylabel("Investment in Trait ($I$)")
    plt.xlim(-6,6)
    plt.show()
    
    
    
    








