def route(user_input):
    """Pick which agent should answer, based on keywords."""
    text = user_input.lower()

    if any(w in text for w in ["mint", "create", "make", "upload", "ipfs", "traits"]):
        return "minting"
    if any(w in text for w in ["sell", "price", "promote", "market", "buyer", "listing", "royalt"]):
        return "marketing"
    if any(w in text for w in ["error", "problem", "connect", "fail", "help", "wallet"]):
        return "support"

    return "minting"  # default