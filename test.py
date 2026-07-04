from tools import search_web

result = search_web.invoke(
    {
        "query": "Latest developments in artificial intelligence"
    }
)

print(result)