from langchain_openai import ChatOpenAI
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda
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
    chunk_size=300,
    chunk_overlap=50,
)

parts = splitter.create_documents([long_text])

# for part in parts:
#     print(part.page_content)
#     print("-" * 30)
    
llm = ChatOpenAI(model="gpt-5-nano", temperature=0)

# LCEL map stage: summarize each chunk
map_prompt = PromptTemplate.from_template("Write a concise summary of the following text:\n{context}")
map_chain = map_prompt | llm | StrOutputParser()

prepare_map_inputs = RunnableLambda(lambda docs: [{"context": doc.page_content} for doc in docs])
map_stage = prepare_map_inputs | map_chain.map()

# LCEL reduce stage: combine the summaries into a final summary
reduce_prompt = PromptTemplate.from_template("Combine the following summaries into a single concise summary:\n{summaries}")
reduce_chain = reduce_prompt | llm | StrOutputParser()

prepare_reduce_inputs = RunnableLambda(lambda summaries: {"summaries": "\n".join(summaries)})
pipeline = map_stage | prepare_reduce_inputs | reduce_chain

result = pipeline.invoke(parts)
print(result)