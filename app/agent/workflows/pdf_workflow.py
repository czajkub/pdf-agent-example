from pydantic_graph import Graph

from app.agent.workflows.nodes import (
    StartNode,
    ClassifyNode,
    GenerateNode,
    RefuseNode,
    TranslateNode
)
from app.agent.workflows.nodes.pdf_node import PDFNode
from app.agent.workflows.nodes.guardrails import GuardrailsNode

pdf_workflow = Graph(
    nodes=(StartNode, PDFNode),
    name="PDFWorkflow"
)