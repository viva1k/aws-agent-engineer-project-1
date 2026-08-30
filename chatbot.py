"""
Customer Support Chatbot - AWS Prompting & LLM Reasoning Project
"""

class CustomerSupportChatbot:
    def __init__(self):
        self.welcome_message = "Hello! Welcome to our customer support. How can I assist you today?"

    def respond(self, user_query):
        query = user_query.lower()
        if "order" in query:
            return "I can help you check your order status. Could you please provide your order ID?"
        elif "refund" in query:
            return "I'm sorry to hear you want a refund. Let me guide you through our return policy."
        else:
            return "Thank you for reaching out. Let me connect you with a specialist who can help."

if __name__ == "__main__":
    bot = CustomerSupportChatbot()
    print(bot.welcome_message)
