from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent

# Import your custom Kali tool from network_tool.py
from network_tool import kali_hping_test

load_dotenv() 

# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    # Current model will be prompted if changes needed.
    model="gemini-3.8-flash",
    # Lower the effect randomness in prompt calls and ensure consistency.
    temperature=0
)

# Register tools with the agent that can called and used.
tools = [
    kali_hping_test
]

# create the agent prompt to follow the instructions depending on the what you want to do.
# These prompt are important because they can show up in the AI agent response. Make sure they are in line with the tools functions.
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="""
    You are a Kali Linux network testing assistant.

    Your responsibilities:
    - Answer networking questions.
    - Explain network commands.
    - Use kali_hping_test when the user explicitly
      requests an ICMP connectivity test.
    - Only test authorized private lab IP addresses.
    - Ask for an IP address if one is not provided.
    - Explain the results returned by your tools.
    """
)

# Interactive conversation loop
while True:
    #Prompt user to ask questions from AI agent.
    query = input("Ask me anything: ")
    # When the user is t

    if query.lower() in ["bye","exit", "quit"]:
        print("Exiting agent...")
        break

    try:

        response = agent.invoke({
            "messages": [
                {"role": "user", "content": query}
            ]
        })

        # Get the final response
        final_message = response["messages"][-1]

        print("Joelle's AI agent:", final_message.content)

    except Exception as e:
        print("Error:", e)















