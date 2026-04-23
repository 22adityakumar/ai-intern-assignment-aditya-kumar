import os
import sys
from huggingface_hub import InferenceClient

def main():
    # 1. Setup API Token
    # It is best practice to use environment variables for keys.
    # You can also paste your token directly here for a quick test: token = "hf_..."
    api_token = os.getenv("HF_TOKEN")
    
    if not api_token:
        print("Error: HF_TOKEN environment variable not found.")
        print("Please set it using: export HF_TOKEN='your_token_here' (Linux/Mac) or set HF_TOKEN='your_token_here' (Windows)")
        sys.exit(1)

    # 2. Initialize the Client
    # We use  "HuggingFaceH4/zephyr-7b-beta" because it is fast, free, and excellent at general questions.
    model_id = "HuggingFaceH4/zephyr-7b-beta"
    client = InferenceClient(model=model_id, token=api_token)

    print(f"--- Connected to {model_id} ---")
    
    # 3. Take User Input
    user_input = input("\nAsk your question: ")

    if not user_input.strip():
        print("Empty input. Exiting.")
        return

    print("\nThinking...")

    try:
        # 4. Send Request to LLM
        # We use the chat_completion method for a conversational response
        response = client.chat_completion(
            messages=[{"role": "user", "content": user_input}],
            max_tokens=500,
            temperature=0.7
        )

        # 5. Print the Response
        answer = response.choices[0].message.content
        print("\n" + "="*30)
        print("MODEL RESPONSE:")
        print("="*30)
        print(answer)
        print("="*30)

    except Exception as e:
        print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    main()
