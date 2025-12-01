import json
from web3 import Web3
from config import RPC_URL, CONTRACT_ADDRESS, CONTRACT_ABI

# --- Initialization ---
w3 = Web3(Web3.HTTPProvider(RPC_URL))
assert w3.is_connected()

contract = w3.eth.contract(address=CONTRACT_ADDRESS, abi=CONTRACT_ABI)

def verify_credential(citizen_address):
    try:
        citizen_address = Web3.to_checksum_address(citizen_address)
        
        stored_hash_bytes = contract.functions.credentials(citizen_address).call()
        
        if stored_hash_bytes == b'\x00' * 32:
            print(f"\n❌ No credential issued for address: {citizen_address}")
            return False
        
        print(f"\n✅ Verified: Credential exists for {citizen_address}")
        print(f"On-chain credential hash: {stored_hash_bytes.hex()}")
        return True
        
    except Exception as e:
        print(f"\n❌ Verification error: {e}")
        return False

if __name__ == "__main__":
    print("=============================================")
    print("=== Identity Credential Verifier Sytem ===")
    print("=============================================")
    
    address = input("Enter citizen's wallet address (0x...): ").strip()
    verify_credential(address)