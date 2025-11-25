import os

# Your Wallet (Private Key should be a Base58 string, similar to Phantom export)
PRIV_KEY = "YOUR_BASE58_PRIVATE_KEY_HERE"
USER_WALLET_ADDR = "YOUR_PUBLIC_WALLET_ADDRESS"

# Wallet to Copy Trade
TARGET_ADDR = "TARGET_WALLET_ADDRESS_TO_TRACK"

# Solana RPC Endpoints (Use Helius, QuickNode, or Alchemy for best results)
# Public endpoints are often too slow for copy trading.
RPC_ENDPOINT = "https://api.mainnet-beta.solana.com"
WSS_ENDPOINT = "wss://api.mainnet-beta.solana.com"

# Jupiter Aggregator API (Best for finding routes)
JUPITER_QUOTE_API = "https://quote-api.jup.ag/v6/quote"
JUPITER_SWAP_API = "https://quote-api.jup.ag/v6/swap"

# Token Addresses
SOL_MINT = "So11111111111111111111111111111111111111112"
USDC_MINT = "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v"

# Trade Settings
# Amount of SOL to spend per buy
BUY_AMOUNT_SOL = 0.1 
SLIPPAGE_BPS = 50  # 0.5%