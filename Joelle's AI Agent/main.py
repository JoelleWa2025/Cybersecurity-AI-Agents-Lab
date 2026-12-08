from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent

# Import your custom Kali tool
from network_tool import kali_hping_test

load_dotenv()

# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    temperature=0
)

# Register tools with the agent
tools = [
    kali_hping_test
]

# Create the agent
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

    query = input("Ask me anything: ")

    if query.lower() in ["exit", "quit"]:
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

        print("\n Joelle's AI agent:", final_message.content)

    except Exception as e:
        print("Error:", e)
















# from dotenv import load_dotenv
# from pydantic import BaseModel
# from langchain_google_genai import ChatGoogleGenerativeAI
# #from langchain_core.prompts import ChatPromptTemplate
# #from langchain_core.output_parsers import PydanticOutputParser
# #from langchain.agents import create_agent
# #from tools import search_tool
# from langchain_core.tools import tool


# load_dotenv()

# # class ResearchResponse(BaseModel):
# #     topic: str
# #     summary: str
# #     sources: list[str]
# #     tools_used: list[str]

# llm = ChatGoogleGenerativeAI(model="gemini-3.8-flash")
# while True:

#     query = input("You: ")

#     if query.lower() in ["exit", "quit"]:
#         break

#     response = llm.invoke(query)

#     print("Gemini:", response.content)
# # parser =PydanticOutputParser(pydantic_object= ResearchResponse)

# # prompt = ChatPromptTemplate.from_messages(
# #     [
# #         (
# #             "system",

# #             """
# #             Hi Joelle's AI Agent you are a research assistant to find information of various
# #             topic. Ans the user query using the neccessart tools.
# #             Wrap the output in this format and provide no other text\n{format_instructions}
# #             """,

# #         ),
# #         ("placeholder", "{chat_history}"),
# #         ("human", "{query}"),
  

# #     ]
# # ).partial(format_instructions=parser.get_format_instructions())

# # tools = [search_tool]
# # agent= create_agent(
# #     model=llm,
# #     system_prompt=prompt,
# #     tools=tools
# # )

# # agent_executor = create_agent(tools=tools, verbose=True)
# # query = input ("Ask me anything and I will do my best to help.")
# # raw_response = agent_executor.invoke({"query": query})

# # try: 
# #     structure_response = parser.parse(raw_response ["messages"][0]["text"])
# #     print(structure_response)
# # except Exception as e:
# #     print("Error Parsing repsonse", e,"Raw Repsonse -", raw_response)

