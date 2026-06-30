import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

load_dotenv()

MODEL = "meta-llama/Llama-3.1-8B-Instruct"


class Agent:
    # child classes override this
    system_prompt = "You are a helpful assistant."
    name = "base"

    def __init__(self):
        self.client = InferenceClient(token=os.environ["HF_TOKEN"])

    def reply(self, user_input):
        response = self.client.chat_completion(
            model=MODEL,
            messages=[
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": user_input},
            ],
            max_tokens=300,
        )
        return response.choices[0].message.content