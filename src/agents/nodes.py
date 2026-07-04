import time

from src.core.logger import logger
from src.memory.memory_manager import memory
from src.services.question_rewriter import QuestionRewriter
from src.retrieval.retrieval_pipeline import RetrievalPipeline
from src.prompts.prompt_builder import PromptBuilder
from src.llm.gemini_service import gemini_service


rewriter = QuestionRewriter()
retriever = RetrievalPipeline()
prompt_builder = PromptBuilder()


def load_memory(state):
    logger.info("Loading conversation history...")

    history = memory.get_history(state["session_id"])

    state["history"] = history

    logger.info("Loaded %d previous messages.", len(history))

    return state


def rewrite_question(state):
    logger.info("Rewriting user question...")

    start = time.perf_counter()

    rewritten = rewriter.rewrite(
        history=state["history"],
        question=state["question"],
    )

    elapsed = time.perf_counter() - start

    logger.info("Question rewritten in %.2f seconds.", elapsed)

    state["rewritten_question"] = rewritten

    return state


def retrieve_documents(state):
    logger.info("Starting document retrieval...")

    start = time.perf_counter()

    result = retriever.retrieve(
        query=state["rewritten_question"],
        top_k=5,
    )

    elapsed = time.perf_counter() - start

    if result is None:
        logger.error("Retriever returned None.")
        raise RuntimeError("Retriever returned no results.")

    state["documents"] = result.documents

    state["sources"] = [
        {
            "source": doc.source,
            "chunk": doc.chunk_number,
        }
        for doc in result.documents
    ]

    state["context"] = "\n\n".join(
        doc.content
        for doc in result.documents
    )

    logger.info(
        "Retrieved %d documents in %.2f seconds.",
        len(result.documents),
        elapsed,
    )

    return state


def has_enough_context(state):
    """
    Decide whether enough context exists.
    """

    docs = state["documents"]

    logger.info("Evaluating retrieved context...")

    if len(docs) >= 3:
        logger.info("Enough context found.")
        return "generate"

    retries = state.get("retry_count", 0)

    if retries >= 1:
        logger.warning(
            "Retry limit reached. Continuing with available context."
        )
        return "generate"

    logger.warning("Insufficient context. Retrying retrieval.")

    state["retry_count"] += 1

    return "retry"


def retry_retrieval(state):
    logger.info("Retrying retrieval...")

    result = retriever.retrieve(
        query=state["rewritten_question"],
        top_k=8,
    )

    if result is None:
        logger.error("Retry retrieval failed.")
        raise RuntimeError("Retry retrieval returned no results.")

    state["documents"] = result.documents

    state["context"] = "\n\n".join(
        doc.content
        for doc in result.documents
    )

    state["sources"] = [
        {
            "source": doc.source,
            "chunk": doc.chunk_number,
        }
        for doc in result.documents
    ]

    logger.info(
        "Retry retrieved %d documents.",
        len(result.documents),
    )

    return state


def build_prompt(state):
    logger.info("Building prompt...")

    state["prompt"] = prompt_builder.build(
        history=state["history"],
        context=state["context"],
        question=state["rewritten_question"],
    )

    logger.info("Prompt built successfully.")

    return state


def generate_answer(state):
    logger.info("Generating answer using Gemini...")

    start = time.perf_counter()

    answer = gemini_service.generate(
        state["prompt"]
    )

    elapsed = time.perf_counter() - start

    state["answer"] = answer

    logger.info(
        "Answer generated in %.2f seconds.",
        elapsed,
    )

    return state


def save_memory(state):
    logger.info("Saving conversation to memory...")

    memory.add_message(
        session_id=state["session_id"],
        role="user",
        content=state["question"],
    )

    memory.add_message(
        session_id=state["session_id"],
        role="assistant",
        content=state["answer"],
    )

    logger.info("Conversation saved successfully.")

    return state