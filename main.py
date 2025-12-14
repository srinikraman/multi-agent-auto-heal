from dotenv import load_dotenv
load_dotenv()

from graph.incident_graph import build_graph

if __name__ == "__main__":
    graph = build_graph()

    result = graph.invoke({
        "issue": "Application down during login"
    })

    print("\nFINAL STATE:")
    print(result)
