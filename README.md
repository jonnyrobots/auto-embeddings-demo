# Using Automated Embeddings Service with Atlas Local 

## Demo - quickstart

In this demo we create an Atlas Local deployment, insert 500 sales call transcripts, generate embeddings using the Automated Embeddings service and the Voyage AI models. Then we run a search across the data to look for feedback requests.

### In the terminal

Navigate to the root of this project and:

1. Run `export MONGODB_ATLAS_LOCAL_PREVIEW=true`
2. Run `export MONGODB_ATLAS_LOCAL_VOYAGE_API_KEY=<KEY>`
3. Run `atlas local setup sales-transcripts --port 27099 --connectWith compass`
4. Run `pipx run bulk_insert.py`

### In Claude Desktop

```TEXT
Use MongoDB MCP and connect to sales-transcripts at localhost:27099, then create embeddings for the transcripts field in the transcripts collection in the sales database.
```

```TEXT
Run a test search query looking for feature requests from customers, no need to wait for the indexing to complete.
```

## Using CLI

In this section we cover using the Atlas CLI to generate embeddings for a sample database

### Pre-requisites

+ Atlas CLI ≥1.53.1
+ Docker

### Step by step

1. Set environment variables - use preview image
`export MONGODB_ATLAS_LOCAL_PREVIEW=true`

2. Set environment variables - provide API key
`export MONGODB_ATLAS_LOCAL_VOYAGE_API_KEY=<key>`

3. Create Atlas Local deployment
`atlas local setup --loadSampleData true embeddings-demo`

4. choose mongosh, select database
`use sample_mflix`

5. Create indexes

```JSON
db.movies.createSearchIndex(
  "vector_index",
  "vectorSearch",
  {
    "fields": [
    {
      "type": "autoEmbed",
      "modality": "text",
      "path": "fullplot",
      "model": "voyage-4"
    }
    ]
  }  
);
```

6. Run the search query

```JSON
db.movies.aggregate([
  {
    "$vectorSearch": {
      "index": "vector_index",
      "path": "fullplot",
      "query": {
        "text": "journey through the country side"
      },
      "numCandidates": 100,
      "limit": 10
    }
  },
  {
    "$project": {
      "_id": 0,
      "title": 1,
      "fullplot": 1,
      "score": {"$meta": "vectorSearchScore"}
    }
  }
])
```

## Using MCP

In this section we cover using the MongoDB MCP to create an auto-embeddings search index on a sample database.

### MCP Pre-requisites

+ Install the MongoDB MCP for your client
+ Set the environment variable for voyage API key
+ Set the environment variable for the search preview feature
+ Use Opus 4.6

```JSON
{
  "mcpServers": {
    "MongoDB": {
      "command": "npx",
      "args": [
        "-y",
        "mongodb-mcp-server",
        "--apiClientId",
        "",
        "--apiClientSecret",
        "",
      "env": {
        "MDB_MCP_VOYAGE_API_KEY": "",
        "MDB_MCP_PREVIEW_FEATURES": "search"
      }   
      ]
    }
  } 
}
```

### Prompt

```BASH
Use MongoDB MCP to create a local deployment with sample data.
Then create a auto-embedding search index on the airbnb database.
Finally run a test search query to show it is working. Don't wait for index to finish building.
```
