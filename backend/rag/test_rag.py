from rag.retriever import search

results = search("Explain AI Catering Assistant")

for doc in results:
    print("=" * 80)
    print(doc.page_content)