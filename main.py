import asyncio
import json
import traceback
from solana.rpc.websocket_api import connect
from solders.pubkey import Pubkey

from config import (
    WSS_ENDPOINT, TARGET_ADDR, USER_WALLET_ADDR, 
    SOL_MINT, BUY_AMOUNT_SOL
)
from helpers.solana_helper import get_client, get_keypair, execute_swap, get_sol_balance

# Common Program IDs for DEXs on Solana
RAYDIUM_V4 = "675kPX9MHTjS2zt1qfr1NYHuzeLXfQM9H24wFSUt1Mp8"
JUPITER_V6 = "JUP6LkbZbjS1jKKwapdHNy74zcZ3tLUZoi5QNyVTaV4"

async def process_transaction(tx_signature, client, wallet):
    """
    When a target TX is detected, fetch details to see if they bought a token.
    """
    try:
        # Wait slightly for the node to index the tx
        await asyncio.sleep(2) 
        
        # Fetch transaction details
        tx = await client.get_transaction(
            tx_signature, 
            max_supported_transaction_version=0
        )
        
        if not tx.value:
            return

        # LOGIC: Parsing Solana Transaction Metadata (PostTokenBalances)
        # We look at the 'postTokenBalances' vs 'preTokenBalances' to see what token increased.
        meta = tx.value.transaction.meta
        pre_balances = meta.pre_token_balances
        post_balances = meta.post_token_balances

        # Find which token balance INCREASED for the Target Wallet
        detected_token = None
        
        # Simple map of account index to mint
        # NOTE: accurate parsing requires mapping account keys from the message, 
        # this is a simplified heuristic for the example.
        
        for post in post_balances:
            if post.owner == TARGET_ADDR:
                # Find matching pre-balance
                pre_amount = 0
                for pre in pre_balances:
                    if pre.account_index == post.account_index:
                        pre_amount = int(pre.ui_token_amount.amount)
                        break
                
                post_amount = int(post.ui_token_amount.amount)

                # If balance increased, they bought this token
                if post_amount > pre_amount:
                    detected_token = post.mint
                    # Ignore SOL and USDC/USDT (stablecoins)
                    if detected_token not in [SOL_MINT, "Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB"]: 
                        print(f"Target BOUGHT: {detected_token}")
                        break

        if detected_token:
            print(f"Triggering Mirror Buy for: {detected_token}")
            await execute_swap(
                client, 
                wallet, 
                SOL_MINT,       # Input: SOL
                detected_token, # Output: The detected token
                BUY_AMOUNT_SOL
            )

    except Exception as e:
        print(f"Error processing transaction: {e}")
        traceback.print_exc()

async def main():
    client = await get_client()
    wallet = get_keypair()
    
    print(f"Bot Running.")
    print(f"Tracking: {TARGET_ADDR}")
    print(f"My Wallet: {wallet.pubkey()}")
    
    balance = await get_sol_balance(client, str(wallet.pubkey()))
    print(f"Current Balance: {balance} SOL")

    # WebSocket Connection to listen for logs
    async with connect(WSS_ENDPOINT) as wss:
        # Subscribe to logs for the target address
        await wss.logs_subscribe(
            filter_=Pubkey.from_string(TARGET_ADDR),
            commitment="confirmed"
        )
        print("Listening for transactions...")

        while True:
            try:
                # Receive new event
                msg = await wss.recv()
                data = json.loads(msg[0].to_json())
                
                if 'params' in data:
                    result = data['params']['result']
                    signature = result['value']['signature']
                    err = result['value']['err']

                    # If successful transaction
                    if not err:
                        print(f"Target Activity Detected: {signature}")
                        # Process in background (don't block the listener)
                        asyncio.create_task(process_transaction(Pubkey.from_string(signature), client, wallet))
                        
            except Exception as e:
                print(f"Connection error: {e}")
                # Reconnect logic usually goes here
                break

if __name__ == "__main__":
    asyncio.run(main())