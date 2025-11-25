# 💡 Essential Knowledge for Bot Success

This file contains critical, non-code requirements that determine if the bot runs successfully and profitably. Read this *before* running `main.py`.

## 🚀 The Speed Requirement (RPC/WSS)

**This is the single most important factor for success.**

* **Problem:** Copy trading is a race. The public Solana RPC endpoints (`api.mainnet-beta.solana.com`) are severely rate-limited and slow. By the time they send you the target's transaction, the target's trade is already executed, and your mirrored trade will fail or suffer severe front-running/price slippage.
* **Solution:** You **MUST** acquire and use a fast, dedicated, low-latency node from a reputable provider.
    * **Recommended Providers:** Helius, QuickNode, Alchemy.
    * **Action:** Replace the default URLs in your `.env` file with your private node's **RPC** and **WSS** (WebSocket) URLs.

## 💰 Priority Fees

* **Function:** Solana uses a localized fee market. A **Priority Fee** tells validators that you are willing to pay extra for your transaction to be placed at the front of the block queue.
* **Location:** Configured in `config.py` as `PRIORITY_FEE`.
* **Current Value:** The bot is set to `100000` micro-lamports.
* **Adjustment:** If the Solana network is congested (high traffic, new popular token launches), you may need to increase this fee to ensure your trade lands before the target's. If your transactions are frequently timing out or failing during high-volume periods, increase this value.

## 🛡️ Trade Filtering Logic

* **How it Works:** The bot reads the **post-token balances** from the target's transaction metadata. It buys a token **if and only if** the target's balance of that token increased, and that token is not SOL or USDC.
* **Limitations:** This logic is highly effective but simple. It does **not** check for:
    * Whether the token is a honey pot.
    * Whether the token's trading function is paused.
    * Liquidity checks (Jupiter handles the route, but a very low-liquidity pool can still cause high slippage).

## 🔑 Key Format

* Ensure your `PRIVATE_KEY` in the `.env` file is the **Base58 string** exported directly from your wallet (e.g., Phantom/Solflare). Do not use the 64-character hexadecimal key or a JSON key file.

***
