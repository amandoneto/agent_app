import sys

from thai_select_agent import ThaiSelectAgent

"""
Interactive program to ask questions to the Thai Select Agent.
"""
class AskQuestions:

    def process_string(self, input_str):
        """
        Processes the input string by capitalizing it and then reversing the resulting string.
        
        Args:
            input_str (str): The string provided by the user.
            
        Returns:
            str: The processed string.
        """
        # 1. Strip whitespace
        processed_str = input_str.strip()      
        
        return processed_str

    def main(self, agent: ThaiSelectAgent):
        """
        Runs the main interactive loop, prompting the user for input until 'exit' is typed.
        """
        print("--- Interactive String Processor Initialized ---")
        print("Type a string to process it (Capitalized and Reversed).")
        print("Type 'exit' to quit the program.")
        print("-" * 40)
        
        while True:
            try:
                # Get user input
                user_input = input("Enter your string > ")
                
                # Check for the exit condition (case-insensitive)
                if user_input.lower() == '':
                    print("\nExiting the processor. Goodbye!")
                    break
                
                # Skip processing if input is empty
                if not user_input.strip():
                    print("Please enter your question or hit enter to quit the program.")
                    continue

                # Process the string
                result = self.process_string(user_input)
                agent.run(result)


            except EOFError:
                # Handle Ctrl+D or end-of-file signal
                print("\nReceived EOF signal. Exiting.")
                break
            except Exception as e:
                # Catch unexpected errors
                print(f"An unexpected error occurred: {e}")
                sys.exit(1)

if __name__ == "__main__":
    agent = ThaiSelectAgent()
    ask = AskQuestions()
    ask.main(agent)