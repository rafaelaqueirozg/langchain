from langchain_openai import ChatOpenAI
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_classic.chains.summarize import load_summarize_chain
from dotenv import load_dotenv

load_dotenv()

long_text = """
Artificial intelligence has transformed how we work and communicate in the modern world.
Machine learning models can now process vast amounts of data and identify patterns that would be impossible for humans to detect manually.
Natural language processing allows computers to understand and generate human language with remarkable accuracy.
Deep learning networks inspired by biological neural systems have achieved breakthrough results in image recognition and computer vision tasks.
The development of large language models has enabled new possibilities for automated content creation and intelligent assistants.
Cloud computing infrastructure provides the computational power necessary to train and deploy these sophisticated AI systems at scale.
Data science has become a critical skill as organizations seek to extract valuable insights from their digital assets.
The ethical implications of artificial intelligence continue to be debated by researchers, policymakers, and the general public.
Transfer learning techniques allow practitioners to adapt pre-trained models to new tasks with minimal additional data and computational resources.
The future of AI promises further innovations in areas such as quantum computing, reinforcement learning, and human-AI collaboration.
"""

splitter = RecursiveCharacterTextSplitter(
    chunk_size=250,
    chunk_overlap=70,
)

parts = splitter.create_documents([long_text])

# for part in parts:
#     print(part.page_content)
#     print("-" * 30)
    
llm = ChatOpenAI(model="gpt-5-nano", temperature=0)

chain_summarize = load_summarize_chain(llm, chain_type="map_reduce", verbose=True)

result = chain_summarize.invoke({"input_documents": parts})
print(result)