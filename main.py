
from providers import select_provider
from chat import normalize_response


print("================================")
print("     MULTI-MODEL AI CHATBOT")
print("================================")

name = input("Enter your name: ")

print("\nWelcome", name)

try:
    provider_name = input(
        "\nChoose provider (openai/gemini): "
    )

    provider = select_provider(provider_name)

except ValueError as error:
    print("ERROR:", error)
    raise SystemExit(0)


print("\nSelected provider:", provider)
print("You can start chatting now!")
print("Type 'exit' to stop the chatbot.")

while True:

    message = input("\nYou: ")

    if message.strip().lower() == "exit":
        print("Chatbot: Goodbye! Have a nice day.")
        break

    elif message.strip() == "":
        print("Chatbot: Please enter a message.")

    else:
        # Local demonstration response, not a live AI response.
        response = f"Your message was received by the {provider} demo."

        print("Chatbot:", normalize_response(response))
