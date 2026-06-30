from agents.minting_agent import MintingAgent
from agents.marketing_agent import MarketingAgent
from agents.support_agent import SupportAgent
from router import route


def main():
    # create one instance of each agent
    agents = {
        "minting": MintingAgent(),
        "marketing": MarketingAgent(),
        "support": SupportAgent(),
    }

    print("Agent team ready (Minting + Marketing + Support). Type 'quit' to exit.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() in ("quit", "exit"):
            print("Goodbye!")
            break

        agent_name = route(user_input)        # router picks
        agent = agents[agent_name]            # get that agent object
        print(f"[routed to: {agent_name} agent]")

        answer = agent.reply(user_input)      # agent answers
        print("Bot:", answer, "\n")


if __name__ == "__main__":
    main()