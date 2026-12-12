"""Chọn câu trả lời trong FAQ với LLM nhỏ."""

from __future__ import annotations

from loguru import logger
from pipecat.frames.frames import Frame, LLMContextFrame, TTSSpeakFrame
from pipecat.processors.aggregators.llm_context import LLMContext
from pipecat.processors.frame_processor import FrameDirection, FrameProcessor
from pipecat.services.llm_service import LLMService

from .config import AgentConfig
from .knowledge import KnowledgeBase
from .prompts import NOT_FOUND_REPLY
from .tools import search_knowledge

DIRECT_MATCH_SCORE = 0.22
DIRECT_MATCH_MARGIN = 0.08


class FAQReplyProcessor(FrameProcessor):
    """Dùng tool lấy ứng viên, dùng LLM chọn mục, phát nguyên văn FAQ."""

    def __init__(self, llm: LLMService, kb: KnowledgeBase, cfg: AgentConfig):
        super().__init__()
        self._llm = llm
        self._kb = kb
        self._cfg = cfg

    async def process_frame(self, frame: Frame, direction: FrameDirection):
        await super().process_frame(frame, direction)
        if isinstance(frame, LLMContextFrame) and direction == FrameDirection.DOWNSTREAM:
            messages = frame.context.get_messages()
            if messages and messages[-1].get("role") == "user":
                question = messages[-1]["content"]
                if isinstance(question, str):
                    await self.push_frame(TTSSpeakFrame(await self._reply(question)), direction)
                    return
        await self.push_frame(frame, direction)

    async def _reply(self, question: str) -> str:
        result = search_knowledge(self._kb, self._cfg, question)
        candidates = result["results"]
        refusal = NOT_FOUND_REPLY.get(self._cfg.language, NOT_FOUND_REPLY["en"])
        if not candidates:
            return refusal

        best = candidates[0]
        next_score = candidates[1]["score"] if len(candidates) > 1 else 0.0
        margin = best["score"] - next_score
        if best["score"] >= DIRECT_MATCH_SCORE and margin >= DIRECT_MATCH_MARGIN:
            return best["answer"]

        options = "\n".join(
            f"{number}. {candidate['question']} {candidate['answer']}"
            for number, candidate in enumerate(candidates, 1)
        )
        context = LLMContext(
            messages=[{"role": "user", "content": f"Câu hỏi: {question}\nMục FAQ:\n{options}"}]
        )
        try:
            selection = await self._llm.run_inference(
                context,
                max_tokens=8,
                system_instruction=(
                    "Chọn mục FAQ trả lời trực tiếp câu hỏi. Chấp nhận lỗi chính tả hoặc lỗi "
                    "nghe từ nếu vẫn hiểu được chủ đề. Chỉ in số thứ tự của mục. "
                    "In 0 nếu không mục nào đủ thông tin."
                ),
            )
        except Exception:
            logger.exception("Không chọn được mục FAQ qua LLM")
            return refusal

        answers = {str(number): hit["answer"] for number, hit in enumerate(candidates, 1)}
        return answers.get((selection or "").strip().rstrip("."), refusal)
