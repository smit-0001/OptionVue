from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict
import numpy as np

# Import our quantitative modules
from black_scholes import black_scholes_price, calculate_greeks
from binomial_tree import binomial_tree_price
from volatility_tools import find_implied_volatility

# --- Pydantic Models ---
class OptionRequest(BaseModel):
    stock_price: float
    strike_price: float
    time_to_maturity: float
    risk_free_rate: float
    volatility: float
    option_type: str
    exercise_style: str

class ImpliedVolRequest(BaseModel):
    stock_price: float
    strike_price: float
    time_to_maturity: float
    risk_free_rate: float
    market_price: float
    option_type: str

class OptionAnalyticsResponse(BaseModel):
    price: float
    greeks: Dict[str, float]

class GreeksSurfaceRequest(BaseModel):
    option_params: OptionRequest
    greek_to_plot: str

# --- FastAPI App Setup ---
app = FastAPI(title="OptionVue API", version="1.0.0")
origins = ["http://localhost:3000"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Live Endpoints ---
@app.post("/price", response_model=OptionAnalyticsResponse)
async def get_option_price(request: OptionRequest):
    try:
        if request.exercise_style == 'european':
            price = black_scholes_price(S=request.stock_price, K=request.strike_price, T=request.time_to_maturity, r=request.risk_free_rate, sigma=request.volatility, option_type=request.option_type)
            greeks = calculate_greeks(S=request.stock_price, K=request.strike_price, T=request.time_to_maturity, r=request.risk_free_rate, sigma=request.volatility, option_type=request.option_type)
        elif request.exercise_style == 'american':
            price = binomial_tree_price(S=request.stock_price, K=request.strike_price, T=request.time_to_maturity, r=request.risk_free_rate, sigma=request.volatility, N=200, option_type=request.option_type)
            greeks = calculate_greeks(S=request.stock_price, K=request.strike_price, T=request.time_to_maturity, r=request.risk_free_rate, sigma=request.volatility, option_type=request.option_type)
        else:
            raise HTTPException(status_code=400, detail="Invalid exercise style.")
        return {"price": price, "greeks": greeks}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/implied-volatility")
async def get_implied_volatility(request: ImpliedVolRequest):
    try:
        iv = find_implied_volatility(S=request.stock_price, K=request.strike_price, T=request.time_to_maturity, r=request.risk_free_rate, market_price=request.market_price, option_type=request.option_type)
        if iv is None:
            raise HTTPException(status_code=400, detail="Could not solve for Implied Volatility.")
        return {"implied_volatility": iv}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# --- NEW ENDPOINT FOR 3D PLOTS ---
@app.post("/greeks-surface")
async def get_greeks_surface(request: GreeksSurfaceRequest):
    p = request.option_params
    greek_to_plot = request.greek_to_plot

    # Create a grid of stock prices and times to maturity
    s_range = np.linspace(p.stock_price * 0.7, p.stock_price * 1.3, 50)
    t_range = np.linspace(p.time_to_maturity, 0.01, 50)
    s_grid, t_grid = np.meshgrid(s_range, t_range)

    # Vectorized calculation for efficiency
    greeks_grid = calculate_greeks(s_grid, p.strike_price, t_grid, p.risk_free_rate, p.volatility, p.option_type)
    z_values = greeks_grid[greek_to_plot]

    return {
        "x": s_range.tolist(),
        "y": t_range.tolist(),
        "z": z_values.tolist()
    }

@app.get("/")
def read_root():
    return {"status": "OptionVue API is running."}