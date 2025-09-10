from scipy.optimize import brentq
from black_scholes import black_scholes_price

def find_implied_volatility(S, K, T, r, market_price, option_type='call'):
    """
    Finds the implied volatility of an option using the Brent's method root-finder.

    Args:
        S (float): Current stock price
        K (float): Option strike price
        T (float): Time to maturity in years
        r (float): Risk-free interest rate
        market_price (float): The observed market price of the option
        option_type (str): 'call' or 'put'

    Returns:
        float: The implied volatility, or None if not found.
    """
    # We need a function whose root we want to find.
    # The function is the difference between the Black-Scholes price and the market price.
    # The root is the volatility (sigma) that makes this difference zero.
    def objective_function(sigma):
        return black_scholes_price(S, K, T, r, sigma, option_type) - market_price

    try:
        # brentq is a robust root-finding algorithm that requires a bracket [a, b]
        # where the function values at a and b have opposite signs.
        # We search for volatility between 0.1% and 500%.
        implied_vol = brentq(objective_function, a=0.001, b=5.0, xtol=1e-6)
    except ValueError:
        # If the root cannot be found in the bracket (e.g., arbitrage opportunity)
        implied_vol = None

    return implied_vol

# This block is for testing the function directly
if __name__ == '__main__':
    # --- Input Parameters ---
    S = 150      # Current stock price
    K = 155      # Strike price
    T = 0.5      # Time to maturity (6 months)
    r = 0.05     # Risk-free rate (5%)
    
    # --- Test Case ---
    # 1. First, we set a "true" volatility to calculate a theoretical market price.
    target_sigma = 0.25
    market_call_price = black_scholes_price(S, K, T, r, target_sigma, 'call')
    
    print(f"--- Implied Volatility Solver Test ---")
    print(f"Assuming a true market price of ${market_call_price:.2f} (calculated with a sigma of {target_sigma:.2%})")

    # 2. Now, we use our solver to see if it can find the original volatility.
    calculated_iv = find_implied_volatility(S, K, T, r, market_call_price, 'call')

    # --- Output Results ---
    if calculated_iv is not None:
        print(f"\nSuccessfully solved for Implied Volatility!")
        print(f"  Calculated IV: {calculated_iv:.2%}")
        print(f"  Original Sigma:  {target_sigma:.2%}")
        # Check if the result is very close to the original
        assert abs(calculated_iv - target_sigma) < 1e-6, "Test failed!"
        print("\nTest Passed: Calculated IV matches the original sigma.")
    else:
        print("Could not solve for implied volatility.")