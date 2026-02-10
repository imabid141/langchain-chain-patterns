from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

load_dotenv()

llm1 = HuggingFaceEndpoint(
    repo_id="deepseek-ai/DeepSeek-V3.2",  # "Qwen/Qwen3-Coder-Next",
    task="text-generation",
    temperature=0.3
)

llm2 = HuggingFaceEndpoint(
    repo_id="Qwen/Qwen3-Coder-Next",
    task="text-generation",
    temperature=0.1
)

model1 = ChatHuggingFace(llm=llm1)

model2 = ChatHuggingFace(llm=llm2)

prompt1 = PromptTemplate(
    template='Generate short and simple notes from the following text \n {text}',
    input_variables=['text']
)

prompt2 = PromptTemplate(
    template='Generate 5 question answers from the following text \n {text}',
    input_variables=['text']
)

prompt3 = PromptTemplate(
    template='Merge the provided notes and quiz into a single document \n notes -> {notes} and {quiz}',
    input_variables=['notes','quiz']
)

parser = StrOutputParser()

parllel_chain = RunnableParallel({
    'notes': prompt1 | model1 | parser,
    'quiz': prompt2 | model2 | parser
})

merge_chain = prompt3 | model1 | parser

chain = parllel_chain | merge_chain

text = """
Cybersecurity refers to the practice of protecting computer systems, networks, and data from digital attacks, unauthorized access, and damage. As organizations increasingly rely on digital infrastructure, cybersecurity has become a critical component of modern technology ecosystems.

One of the primary goals of cybersecurity is to ensure the confidentiality, integrity, and availability of information—often referred to as the CIA triad. Confidentiality ensures that sensitive data is accessible only to authorized users, integrity ensures that data is not altered maliciously, and availability ensures that systems and data remain accessible when needed.

Common cybersecurity threats include malware, phishing attacks, ransomware, denial-of-service (DoS) attacks, and insider threats. Attackers often exploit software vulnerabilities, weak passwords, or human error to gain access to systems. Social engineering remains one of the most effective attack techniques, as it targets human behavior rather than technical weaknesses.

Cybersecurity defenses involve multiple layers, including network security, endpoint protection, encryption, identity and access management, and continuous monitoring. Security policies, employee awareness training, and regular system updates play a crucial role in reducing risk.

With the rise of cloud computing, remote work, and Internet of Things (IoT) devices, the attack surface has expanded significantly. As a result, organizations must adopt proactive security strategies, such as threat intelligence, incident response planning, and zero-trust architectures, to defend against evolving cyber threats.
"""

result = chain.invoke({'text':text})

print(result)

chain.get_graph().print_ascii()
