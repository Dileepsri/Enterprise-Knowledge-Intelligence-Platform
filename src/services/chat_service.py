# from src.agents.workflow import workflow
# from src.core.logger import logger


# class ChatService:
#     """
#     Chat Service

#     Responsible for delegating chat requests to the
#     LangGraph workflow and returning the final response.
#     """

#     def __init__(self):
#         self.workflow = workflow

#     def ask(
#         self,
#         session_id: str,
#         question: str,
#     ):
#         logger.info("=" * 80)
#         logger.info("NEW CHAT REQUEST")
#         logger.info("=" * 80)
#         logger.info("Session: %s", session_id)
#         logger.info("User Question: %s", question)
#         logger.info("Running LangGraph Workflow...")

#         try:
#             result = self.workflow.run(
#                 session_id=session_id,
#                 question=question,
#             )

#             logger.info("Workflow completed successfully.")

#             return {
#                 "question": question,
#                 "rewritten_question": result["rewritten_question"],
#                 "context": result["context"],
#                 "answer": result["answer"],
#                 "sources": result["sources"],
#             }

#         except Exception:
#             logger.exception("Chat workflow failed.")
#             raise


# chat_service = ChatService()
from langsmith import traceable

from src.agents.workflow import workflow
from src.core.logger import logger


class ChatService:
    """
    Chat Service

    Responsible for delegating chat requests to the
    LangGraph workflow.
    """

    def __init__(self):
        self.workflow = workflow

    @traceable(name="Chat Request")
    def ask(
        self,
        session_id: str,
        question: str,
    ):
        logger.info("=" * 80)
        logger.info("NEW CHAT REQUEST")
        logger.info("=" * 80)
        logger.info("Session: %s", session_id)
        logger.info("User Question: %s", question)
        logger.info("Running LangGraph Workflow...")

        try:

            result = self.workflow.run(
                session_id=session_id,
                question=question,
            )

            logger.info("Workflow completed successfully.")

            return {
                "question": question,
                "rewritten_question": result["rewritten_question"],
                "context": result["context"],
                "answer": result["answer"],
                "sources": result["sources"],
            }

        except Exception:
            logger.exception("Chat workflow failed.")
            raise


chat_service = ChatService()