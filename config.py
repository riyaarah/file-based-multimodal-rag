# config.py

# Azure OpenAI
AZURE_OPENAI_ENDPOINT = "https://intern-testing-us2-resource.cognitiveservices.azure.com/"
AZURE_OPENAI_API_KEY = ""  # Will be read from env
AZURE_OPENAI_DEPLOYMENT = "gpt-4o-mini"
AZURE_OPENAI_API_VERSION = "2024-12-01-preview"

# Embedding model
EMBEDDING_MODEL = "sentence-transformers/all-mpnet-base-v2"

# Chunking
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

# Grounding checks
MIN_CHUNKS = 1
MIN_SCORE = 0.4
