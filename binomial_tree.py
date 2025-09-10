import numpy as np

def binomial_tree_price(S, K, T, r, sigma, N, option_type='call', exercise_style='american'):
    """
    Prices an option using the Cox-Ross-Rubinstein (CRR) Binomial Tree model.

    Args:
        S (float): Current stock price
        K (float): Option strike price
        T (float): Time to maturity in years
        r (float): Risk-free interest rate
        sigma (float): Volatility of the stock
        N (int): Number of time steps in the tree (e.g., 100)
        option_type (str): 'call' or 'put'
        exercise_style (str): 'american' or 'european'

    Returns:
        float: The theoretical price of the option.
    """
    # 1. --- Calculate Tree Parameters ---
    dt = T / N  # Time step
    u = np.exp(sigma * np.sqrt(dt))  # Up factor
    d = 1 / u  # Down factor
    p = (np.exp(r * dt) - d) / (u - d)  # Risk-neutral probability of an up move

    # 2. --- Generate Terminal Stock Prices (at expiration) ---
    # Create an array of stock prices at the final nodes of the tree
    terminal_prices = S * (u ** np.arange(N, -1, -1)) * (d ** np.arange(0, N + 1, 1))

    # 3. --- Calculate Option Payoff at Expiration ---
    if option_type == 'call':
        option_values = np.maximum(0, terminal_prices - K)
    else: # put
        option_values = np.maximum(0, K - terminal_prices)

    # 4. --- Backward Induction ---
    # Work backward from the final nodes to the present
    for i in range(N - 1, -1, -1):
        # Calculate the expected future value of the option at each node
        expected_value = (p * option_values[:-1] + (1 - p) * option_values[1:]) * np.exp(-r * dt)
        
        # For American options, check for early exercise
        if exercise_style == 'american':
            # Calculate stock prices at the current time step
            current_prices = S * (u ** np.arange(i, -1, -1)) * (d ** np.arange(0, i + 1, 1))
            if option_type == 'call':
                intrinsic_value = np.maximum(0, current_prices - K)
            else: # put
                intrinsic_value = np.maximum(0, K - current_prices)
            
            # The option's value is the greater of holding it or exercising it early
            option_values = np.maximum(expected_value, intrinsic_value)
        else: # For European options, there is no early exercise
            option_values = expected_value

    # The first element of the final array is the option's price today
    return option_values[0]

# This block is for testing the function directly
if __name__ == '__main__':
    # --- Input Parameters ---
    S = 150      # Current stock price
    K = 155      # Strike price
    T = 0.5      # Time to maturity (6 months)
    r = 0.05     # Risk-free rate (5%)
    sigma = 0.25 # Volatility (25%)
    N = 200      # Number of steps in the tree (higher N = more accuracy)

    # --- Calculations ---
    american_call_price = binomial_tree_price(S, K, T, r, sigma, N, 'call', 'american')
    american_put_price = binomial_tree_price(S, K, T, r, sigma, N, 'put', 'american')
    
    # For comparison, let's price a European put using the same model
    from black_scholes import black_scholes_price
    european_put_bs = black_scholes_price(S, K, T, r, sigma, 'put')

    # --- Output Results ---
    print(f"--- Binomial Tree Analysis (N={N} steps) ---")
    print(f"Stock Price: ${S:.2f}, Strike Price: ${K:.2f}")
    print(f"Time to Maturity: {T*12:.0f} months, Risk-Free Rate: {r:.2%}, Volatility: {sigma:.2%}\n")
    
    print(f"American Call Price: ${american_call_price:.2f}")
    print(f"American Put Price:  ${american_put_price:.2f}\n")
    
    print(f"--- Comparison ---")
    print(f"A non-dividend paying American call should have the same price as a European call.")
    print(f"An American put is worth more than a European put due to the early exercise premium.")
    print(f"  European Put Price (Black-Scholes): ${european_put_bs:.2f}")