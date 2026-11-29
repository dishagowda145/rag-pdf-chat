"""Same idea with LlamaIndex, to compare with the LangChain version.

Run:  python -m app.llama_index_demo path/to/file.pdf "your question"
"""
import sys


def ask_with_llamaindex(pdf_path: str, question: str) -> str:
    from llama_index.core import Settings, SimpleDirectoryReader, VectorStoreIndex
    from llama_index.embeddings.huggingface import HuggingFaceEmbedding
    from llama_index.llms.openai import OpenAI

    Settings.embed_model = HuggingFaceEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")
    Settings.llm = OpenAI(model="gpt-4o-mini", temperature=0)

    docs = SimpleDirectoryReader(input_files=[pdf_path]).load_data()
    index = VectorStoreIndex.from_documents(docs)
    return str(index.as_query_engine(similarity_top_k=4).query(question))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print('Usage: python -m app.llama_index_demo file.pdf "question"')
        sys.exit(1)
    print(ask_with_llamaindex(sys.argv[1], sys.argv[2]))
