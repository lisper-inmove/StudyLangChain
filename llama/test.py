from langchain_community.llms import Ollama

llm = Ollama(model="llama2", base_url="http://192.168.200.3:11434")

response = llm.invoke("今天的天气怎么样？")

print(response)
