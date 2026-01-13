from langchain.prompts.chat import (ChatPromptTemplate,
                                    HumanMessagePromptTemplate,
                                    SystemMessagePromptTemplate)
from langchain_ollama import ChatOllama

chat = ChatOllama(
    model="llama2",
    temperature=0,
    base_url="http://192.168.200.3:11434",
)

template = ("Your are a helpful assistant that translates {input_language} to"
            "{output_language}")
system_message_prompt = SystemMessagePromptTemplate.from_template(template)

human_template = "{text}"
human_message_prompt = HumanMessagePromptTemplate.from_template(human_template)

chat_prompt = ChatPromptTemplate.from_messages(
    [system_message_prompt, human_message_prompt])
chat_prompt.format_messages(input_language="English",
                            output_language="French",
                            text="I love programming")

print(chat_prompt)

chain = chat_prompt | chat

ret = chain.invoke({
    "input_language": "English",
    "output_language": "French",
    "text": "I love programming"
})
print(ret)
