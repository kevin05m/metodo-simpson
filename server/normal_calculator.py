import numpy as np

SQRT_2PI = np.sqrt(2 * np.pi) # raiz de 2PI

def normal_pdf(x: float) -> float:
    # f(x) = (1 / sqrt(2*pi)) * exp(-x^2 / 2)
    return (1.0 / SQRT_2PI) * np.exp(-0.5 * x**2)

def simpsons_rule(f, a: float, b: float, n: int = 1000) -> float:
    if n % 2 != 0:
        n += 1 
        
    h = (b - a) / n
    integral = f(a) + f(b)
    
    for i in range(1, n):
        x_i = a + i * h
        if i % 2 == 1:
            integral += 4 * f(x_i)
        else:
            integral += 2 * f(x_i)
            
    integral *= (h / 3.0)
    return integral

def cumulative_probability(z: float, lower_limit: float = -6.0) -> float:
    # P(Z <= z)
    if z < lower_limit:
        return 0.0
    return simpsons_rule(normal_pdf, lower_limit, z, n=1000)

def single_limit_probability(x: float, mu: float, sigma: float, is_less_than: bool = True) -> dict:
    # P(X <= x) o P(X >= x)

    # No tiene altura si sigma es 0
    if sigma <= 0:
        raise ValueError("La desviación estándar (sigma) debe ser positiva.")
        
    z_score = (x - mu) / sigma
    prob_less_than_z = cumulative_probability(z_score)
    
    if is_less_than:
        result = prob_less_than_z
    else:
        result = 1.0 - prob_less_than_z
        
    return {
        "z_score": z_score,
        "P(Z <= z)": prob_less_than_z,
        "probability": result
    }

def range_probability(x1: float, x2: float, mu: float, sigma: float) -> dict:
    # P(x1 <= X <= x2)
    if sigma <= 0:
        raise ValueError("La desviación estándar (sigma) debe ser positiva.")
    if x1 >= x2:
         raise ValueError("El límite inferior (x1) debe ser menor que el límite superior (x2).")
    
    z1_score = (x1 - mu) / sigma
    z2_score = (x2 - mu) / sigma
    
    prob_z1 = cumulative_probability(z1_score)
    prob_z2 = cumulative_probability(z2_score)
    
    result = prob_z2 - prob_z1
    
    return {
        "z1": z1_score,
        "z2": z2_score,
        "P(Z <= z1)": prob_z1,
        "P(Z <= z2)": prob_z2,
        "probability": result
    }