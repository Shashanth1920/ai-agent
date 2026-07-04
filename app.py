from langchain_core.messages import HumanMessage

from graph import graph

while True:

    question = input("You: ")

    if question.lower() == "exit":
        break

    result = graph.invoke(
        {
            "messages": [
                HumanMessage(question)
            ]
        }
    )

    print()

    print(result["messages"][-1].content)

    print()