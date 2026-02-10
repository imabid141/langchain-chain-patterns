from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser

load_dotenv()


prompt1 = PromptTemplate(
    template='Generate a detailed report on {topic}',
    input_variables=['topic']
)

prompot2 = PromptTemplate(
    template='Generate a five pointer summary from the following text \n {text}',
    input_variables=['text']
)

llm = HuggingFaceEndpoint(
    repo_id="deepseek-ai/DeepSeek-V3.2",  # "Qwen/Qwen3-Coder-Next",
    task="text-generation"
)

model = ChatHuggingFace(llm=llm)

parser = StrOutputParser()

chain = prompt1 | model | parser | prompot2 | model | parser

result = chain.invoke({'topic':'Cybersecurity'})

print(result)

# Visualise the chain
chain.get_graph().print_ascii()