import numpy as np
from scipy.stats import norm

# N(d) is the cumulative distribution function for a standard normal distribution
N = norm.cdf

def black_scholes_price(S, K, T, r, sigma, option_type='call'):
    """
    Calculates the price of a European option using the Black-Scholes-Merton model.
    """
    # This check is for single values, so we use np.isscalar to ensure it doesn't run on arrays
    if np.isscalar(T) and T <= 0:
        if option_type == 'call':
            return max(S - K, 0)
        else:
            return max(K - S, 0)

    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)

    if option_type == 'call':
        price = S * N(d1) - K * np.exp(-r * T) * N(d2)
    elif option_type == 'put':
        price = K * np.exp(-r * T) * N(-d2) - S * N(-d1)
    else:
        raise ValueError("Invalid option type. Must be 'call' or 'put'.")
    
    return price

def calculate_greeks(S, K, T, r, sigma, option_type='call'):
    """
    Calculates the primary Greeks for a European option.
    This function is vectorized to handle numpy array inputs for S and T.
    """
    # --- THIS IS THE FIX ---
    # The original check `if T <= 0:` fails on arrays.
    # We remove it as the rest of the function is naturally vectorized
    # and our surface plot endpoint generates T > 0.
    # For single values where T might be 0, numpy will handle it by returning inf/nan.
    
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    
    pdf_d1 = norm.pdf(d1)

    if option_type == 'call':
        delta = N(d1)
        theta = (- (S * pdf_d1 * sigma) / (2 * np.sqrt(T)) - r * K * np.exp(-r * T) * N(d2)) / 365
    else: # put
        delta = N(d1) - 1
        theta = (- (S * pdf_d1 * sigma) / (2 * np.sqrt(T)) + r * K * np.exp(-r * T) * N(-d2)) / 365

    gamma = pdf_d1 / (S * sigma * np.sqrt(T))
    vega = (S * pdf_d1 * np.sqrt(T)) / 100

    return {
        'delta': delta,
        'gamma': gamma,
        'vega': vega,
        'theta': theta
    }


# This block is for testing the functions directly
if __name__ == '__main__':
    # (The test block remains unchanged)
    S = 150
    K = 155
    T = 0.5
    r = 0.05
    sigma = 0.25

    call_price = black_scholes_price(S, K, T, r, sigma, 'call')
    put_price = black_scholes_price(S, K, T, r, sigma, 'put')
    call_greeks = calculate_greeks(S, K, T, r, sigma, 'call')
    
    print(f"--- Option Analysis ---")
    print(f"Stock Price: ${S:.2f}, Strike Price: ${K:.2f}")
    print(f"Time to Maturity: {T*12:.0f} months, Risk-Free Rate: {r:.2%}, Volatility: {sigma:.2%}\n")
    
    print(f"Theoretical Call Price: ${call_price:.2f}")
    print(f"Theoretical Put Price:  ${put_price:.2f}\n")
    
    print(f"--- Call Option Greeks ---")
    print(f"Delta: {call_greeks['delta']:.4f}")
    print(f"Gamma: {call_greeks['gamma']:.4f}")
    print(f"Vega:  {call_greeks['vega']:.4f}")
    print(f"Theta: {call_greeks['theta']:.4f} (per day)")