from langchain.schema import AIMessage, HumanMessage, SystemMessage
from langchain_ollama import ChatOllama

chat = ChatOllama(
    model="llama2",
    temperature=0,
    base_url="http://192.168.200.3:11434",
)

ret = chat.predict_messages([
    HumanMessage(content=("Translate this sentence from English to French.",
                          "I Love Programming"))
])

print(ret)

# messages = [
#     (
#         "system",
#         "You are a helpful assistant that translates English to French. Translate the user sentence.",
#     ),
#     ("human", "I love programming."),
# ]

# ai_msg = chat.invoke(messages)
# print(ai_msg)
