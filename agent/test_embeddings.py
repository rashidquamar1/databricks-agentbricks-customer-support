
from databricks.sdk import WorkspaceClient

# Connect using your existing Databricks CLI profile
w = WorkspaceClient(profile="free-edition")

# Generate an embedding for a sample sentence
response = w.serving_endpoints.query(
    name="databricks-gte-large-en",
    input="My payment was declined by the bank."
)

# Extract the embedding vector
vector = response.data[0].embedding

print("Embedding generated successfully!")
print("Vector dimensions:", len(vector))
print("First 10 values:", vector[:10])
