import sys
import os

# Add the parent directory to sys.path so we can import from agents
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.index import conversation_agent

def main():
    print("==================================================")
    print("   AI Chat Assistant - Terminal Mode")
    print("   (Type 'exit' or 'quit' to stop)")
    print("==================================================")
    
    while True:
        try:
            query = input("\nYou: ")
            
            if query.lower() in ['exit', 'quit']:
                print("\nGoodbye!")
                break
                
            if not query.strip():
                continue
                
            print("\nAssistant thinking...", end="\r")
            response = conversation_agent(query)
            
            # Clear "Assistant thinking..." line
            print(" " * 30, end="\r")
            print(f"Assistant: {response}")
            
        except KeyboardInterrupt:
            print("\n\nExiting...")
            break
        except Exception as e:
            print(f"\n[ERROR] An error occurred: {e}")

if __name__ == "__main__":
    main()
