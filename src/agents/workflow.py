from langgraph.graph import END, StateGraph

from src.agents.state import AgentState
from src.agents.nodes import (
    build_prompt,
    generate_answer,
    has_enough_context,
    load_memory,
    retrieve_documents,
    retry_retrieval,
    rewrite_question,
    save_memory,
)
from src.core.logger import logger


class LangGraphWorkflow:
    """
    Enterprise LangGraph Workflow

    Workflow:

        Load Memory
              │
              ▼
        Rewrite Question
              │
              ▼
        Retrieve Documents
              │
              ▼
      Enough Context?
        │          │
       Yes         No
        │          │
        ▼          ▼
   Build Prompt  Retry Retrieval
        │          │
        └──────┬───┘
               ▼
       Generate Answer
               │
               ▼
         Save Memory
               │
               ▼
              END
    """

    def __init__(self):

        logger.info("Building LangGraph workflow...")

        graph = StateGraph(AgentState)

        # --------------------------------------------------
        # Nodes
        # --------------------------------------------------

        graph.add_node("load_memory", load_memory)

        graph.add_node(
            "rewrite_question",
            rewrite_question,
        )

        graph.add_node(
            "retrieve_documents",
            retrieve_documents,
        )

        graph.add_node(
            "retry_retrieval",
            retry_retrieval,
        )

        graph.add_node(
            "build_prompt",
            build_prompt,
        )

        graph.add_node(
            "generate_answer",
            generate_answer,
        )

        graph.add_node(
            "save_memory",
            save_memory,
        )

        # --------------------------------------------------
        # Workflow
        # --------------------------------------------------

        graph.set_entry_point("load_memory")

        graph.add_edge(
            "load_memory",
            "rewrite_question",
        )

        graph.add_edge(
            "rewrite_question",
            "retrieve_documents",
        )

        graph.add_conditional_edges(
            "retrieve_documents",
            has_enough_context,
            {
                "generate": "build_prompt",
                "retry": "retry_retrieval",
            },
        )

        graph.add_edge(
            "retry_retrieval",
            "build_prompt",
        )

        graph.add_edge(
            "build_prompt",
            "generate_answer",
        )

        graph.add_edge(
            "generate_answer",
            "save_memory",
        )

        graph.add_edge(
            "save_memory",
            END,
        )

        self.graph = graph.compile()

        logger.info("LangGraph workflow compiled successfully.")

    def run(
        self,
        session_id: str,
        question: str,
    ):

        logger.info("Executing LangGraph workflow...")

        state = {
            "session_id": session_id,
            "question": question,
            "rewritten_question": "",
            "history": [],
            "documents": [],
            "context": "",
            "prompt": "",
            "answer": "",
            "sources": [],
            "retry_count": 0,
        }

        result = self.graph.invoke(state)

        logger.info("LangGraph execution completed.")

        return result


workflow = LangGraphWorkflow()