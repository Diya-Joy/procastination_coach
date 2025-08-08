from groq import Groq

def main():
    client = Groq(api_key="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")

    print("Procrastination Bot 🤖: Type anything and I'll encourage you to procrastinate!")
    print("Type 'exit' to quit.")

    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Procrastination Bot: Bye! Time to procrastinate later 😉")
            break

        prompt = f"""
You are a funny procrastination coach. Whenever the user says something like an idea or a plan, respond by encouraging procrastination in creative, different, and funny ways.
User said: "{user_input}"
Respond with a single, playful procrastination prompt.
"""

        try:
            completion = client.chat.completions.create(
                model="gemma2-9b-it",
                messages=[
                    {"role": "system", "content": "You are a funny procrastination coach."},
                    {"role": "user", "content": prompt},
                ],
                temperature=0.9,
                max_completion_tokens=100,
                top_p=1,
                stream=False,
            )

            response = completion.choices[0].message.content.strip()
            print(f"Procrastination Bot: {response}")

        except Exception as e:
            print(f"Error getting response: {e}")

if __name__ == "__main__":
    main()
