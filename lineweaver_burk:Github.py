import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress

substrate_input = input("Enter substrate concentrations [S] in mM, separated by commas: ")
v0_input = input("Enter corresponding initial velocities v₀, separated by commas: ")

substrate_conc = np.array([float(x.strip()) for x in substrate_input.split(',')])
reaction_velocity = np.array([float(x.strip()) for x in v0_input.split(',')])

inv_S = 1 / substrate_conc
inv_v = 1 / reaction_velocity

slope, intercept, r_value, p_value, std_err = linregress(inv_S, inv_v)

Vmax = 1 / intercept
Km = slope * Vmax

print(f"Slope: {slope:.3f}, Intercept: {intercept:.3f}")
plt.figure(figsize=(8, 5))
plt.xlim(0, 3)
plt.ylim(0, 25)
plt.scatter(inv_S, inv_v, color='blue', label='Data')
plt.plot(inv_S, slope * inv_S + intercept, color='red', label='Fit')
plt.xlabel('1 / [S] (1/mM)')
plt.ylabel('1 / v (1/velocity)')
plt.title('Lineweaver-Burk Plot')
plt.legend()
plt.grid(True)
plt.show()
