
def normalize_response(response):

    if not response:
        return "No response received."

    response = response.strip()

    if not response:
        return "No response received."

    return response


def handle_chat_response(response):
    
    try:
        if callable(response):
            response = response()

        result = normalize_response(response)

        print("Chatbot:", result)

        return result

    except Exception as error:

        result = "Error: " + str(error)

        print("Chatbot:", result)

        return result
class Conversation:
    
    def __init__(self):
        self.messages = []

    def add_message(self, role, message):
        self.messages.append({
            "role": role,
            "message": message
        })