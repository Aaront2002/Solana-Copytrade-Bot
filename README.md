# Solana Mirror Trade Bot

A high-speed Python bot that tracks a target wallet on the Solana blockchain and mirrors their token purchases automatically using the Jupiter Aggregator.

## Features
- **Real-time Tracking**: Uses WebSockets to listen for target wallet transactions instantly.
- **Smart Routing**: Uses Jupiter API (v6) to find the best swap routes.
- **Filtering**: Automatically ignores SOL transfers and stablecoin swaps (USDC/USDT), focusing only on new token buys.

## Setup

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt