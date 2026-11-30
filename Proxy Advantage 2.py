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
    
    def cost(self, I):
        
        return (self.c / 2) * (I ** 2)
    
    def utility(self, I, metacontext, noise = None):
            
        agg_utility = 0
        
        for evaluator, weight, noise in zip(metacontext.evaluators, metacontext.weights, noise):
            
            reward = evaluator.reward(self.P, self.trait(I), noise)
            cost = ((self.c)/2) * (I ** 2)
            
            agg_utility += weight * (reward - cost)
        
        return agg_utility
    
    def optimal_response(self, metacontext, noise = None):
        
        def objective(I):
            
            u = -self.utility(I, metacontext, noise)
            return u
            
        res = minimize_scalar(objective, bounds = (0, 50), method = 'bounded')
        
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
    
    def __init__(self, alpha, beta):
        
        self.a = alpha
        self.b = beta
        
    def evaluation(self, proxy, trait, noise = 0.0):
        
        evaluation = self.a * proxy + self.b * trait + noise
        
        return evaluation
        
    def reward(self, proxy, trait, noise = 0.0):
        """social reward saturates forwards and backwards"""
        
        evaluation = self.evaluation(proxy, trait, noise)
        
        return 1/(1+np.exp(-evaluation))
    
"""

Metacontext
    - collects evaluators
    - weighting

"""

class Metacontext:
    
    def __init__(self, evaluators, weights = None):
        
        self.evaluators = evaluators
        
        if weights is None:
            """equally weight evaluators by default"""
            
            self.weights = np.ones(len(evaluators)) / len(evaluators)
            
        else:
            """make weights relative, i.e., equal to 1"""
            
            self.weights = np.asarray(weights) / np.asarray(weights).sum()
            
    def weighted_reward(self, proxy, trait, noises = None):
        
        if noises is None:
            
            noises = np.zeros(len(self.evaluators))
            
        rewards = np.array([
            evaluator.reward(proxy, trait, noise) 
            for evaluator, noise in zip(self.evaluators, noises)
            ])
        
        weighted_reward = 0
        
        for weight, reward in zip(self.weights, rewards):
            
            weighted_reward += weight * reward
            
        return weighted_reward
    
    def weighted_evaluation(self, proxy, trait, noises = None):
        
        if noises is None:
            
            noises = np.zeros(len(self.evaluators))
            
        evaluations = np.array([
            evaluator.evaluation(proxy, trait, noise)
            for evaluator, noise in zip(self.evaluators, noises)
            ])

        weighted_eval = 0
        
        for weight, evaluation in zip(self.weights, evaluations):
            
            weighted_eval += weight * evaluation
            
        return weighted_eval
    
def run_sim(proxy_range, noise_variance = 0.0, c = 0.1, gamma = 0.5, alpha = [1.0], beta = [2.0]):
    
    results_i = []

    metacontext = Metacontext([Evaluator(a, b) for a, b in zip(alpha, beta)])
    
    for p in proxy_range:
        
        noise = [np.random.normal(0, np.sqrt(noise_variance)) for evaluator in range(len(metacontext.evaluators))]
        agent = Agent(p,c,gamma)
        
        I_star = agent.optimal_response(metacontext, noise)
    
        results_i.append(I_star)
        
    return results_i

def contour(reward, proxy, alpha = 1.0, beta = 2.0, gamma = 0.5):

    investments = []    
    
    for s in reward:
        
        inside = (np.log(s/(1-s)) - alpha*proxy)/beta
        
        investment = np.where(inside >= 0, inside**(1/gamma), np.nan)
        investments.append(investment)
        
    return investments
  
if __name__ == "__main__":
    
    proxies = np.linspace(-6,6,300)
    num_evaluators = 50
    
    alpha = [1.0]
    beta = [2.0]
    
    i_vals = run_sim(proxies, noise_variance = 0.1, alpha = alpha, beta = beta)
    plt.scatter(proxies, i_vals, s = 7, alpha = 0.6, label = "Agents (under noisy evaluation)")
    
    i_vals_perf = run_sim(proxies, alpha = alpha, beta = beta)
    plt.plot(proxies, i_vals_perf, color = 'black', linewidth = 1.4, label = "Expected Optimal Investment")
    '''
    alpha2 = [np.random.uniform(0,1.5) for evaluator in range(num_evaluators)]
    beta2 = [2.0 for evaluator in range(num_evaluators)]
    
    i_vals = run_sim(proxies, noise_variance = 0.1, alpha = alpha2, beta = beta2)
    plt.scatter(proxies, i_vals, s = 7, alpha = 0.6, label = "Agents (under noisy evaluation)")
    
    i_vals_perf = run_sim(proxies, alpha = alpha2, beta = beta2)
    plt.plot(proxies, i_vals_perf, color = 'black', linewidth = 1.4, label = "Expected Outcome")
    '''
    
    frewards = np.linspace(-6, 8, 20)
    rewards = 1/(1+np.exp(-frewards))
    
    contours = contour(rewards, proxies)
    
    for i, line in enumerate(contours):
        
        plt.plot(proxies, line, color = 'black', linewidth = 0.4, ls= '--', label = "Equal-reward lines" if i == 0 else None)
    
    plt.grid(alpha = 0.25)
    plt.title("Optimal Investment ($I^*$) vs. Proxy Value ($P$)")
    plt.legend(loc = "best", bbox_to_anchor = (1.01, 1))
    plt.tight_layout()
    plt.xlabel("Proxy Value($P$)")
    plt.ylabel("Optimal Investment in Trait ($I^*$)")
    plt.ylim(0, 2)
    plt.xlim(-6,6)
    plt.show()
    
    
    
    








