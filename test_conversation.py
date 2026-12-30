
import unittest

from chat import Conversation


class TestConversationManagement(unittest.TestCase):

    def test_two_independent_conversations(self):
        conversation_one = Conversation()
        conversation_two = Conversation()

        conversation_one.add_message("user", "Hello")
        conversation_one.add_message("assistant", "Hi!")

        conversation_two.add_message("user", "What is Python?")

        self.assertEqual(len(conversation_one.messages), 2)
        self.assertEqual(len(conversation_two.messages), 1)

    def test_messages_remain_separate(self):
        conversation_one = Conversation()
        conversation_two = Conversation()

        conversation_one.add_message("user", "Hello")

        self.assertEqual(len(conversation_two.messages), 0)

    def test_message_lists_are_different(self):
        conversation_one = Conversation()
        conversation_two = Conversation()

        self.assertIsNot(
            conversation_one.messages,
            conversation_two.messages
        )


if __name__ == "__main__":
    unittest.main()
