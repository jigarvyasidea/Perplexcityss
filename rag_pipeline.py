from langchain_community.document_loaders.firecrawl import FireCrawlLoader


loader = FireCrawlLoader(
    api_key="fc-3a2966f411ca4c8fad7f1cabde384ea6",
     url="https://bloggingos.com/about",
      mode="scrape"
)

docs = loader.load()

for doc in docs:
    print(doc.page_content)  
    print(doc.metadata)      # prints metadata like source URL