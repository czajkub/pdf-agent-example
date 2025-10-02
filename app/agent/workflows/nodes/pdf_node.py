from dataclasses import dataclass

from pydantic_graph import BaseNode, GraphRunContext, End

from app.agent.workflows.generation_events import WorkflowState


@dataclass
class PDFNode(BaseNode[WorkflowState, dict, str]):
    """Node that uses your custom agent."""

    async def run(self, ctx: GraphRunContext[WorkflowState, dict]) -> 'End[str]':
        pdf_agent = ctx.deps['pdf_agent']
        pdf_path = ctx.deps.get('pdf_path', 'example.pdf')

        result = await pdf_agent.process_request(
            ctx.state.current_message,
            pdf_path
        )

        # Store result for next node or return directly
        ctx.state.generated_response = result
        return End(result)  # or End(result) to finish workflow