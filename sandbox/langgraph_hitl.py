"""Exploratory sandbox: Human-in-the-Loop with LangGraph.
"""
from typing import TypedDict, Literal
from langgraph.graph import StateGraph, START, END
from langgraph.types import interrupt, Command
from langgraph.checkpoint.memory import InMemorySaver

class EstadoTriagem(TypedDict):
    """State shared between the graph nodes."""

    caso: str
    parecer_sugerido: str
    decisao_humana: str

def gerar_parecer(state: EstadoTriagem) -> dict:
    """Generates a mocked assessment (the real LLM call goes here in the real system).
    
    Args:
        state: Current state of the graph.
        
    Returns:
        State update with the suggested assessment.
    """
    
    return {"parecer_sugerido": f"Sugestão: apto (índice 82%) para o caso '{state['caso']}'"}

def aguardar_homologacao(state: EstadoTriagem) -> dict:
    """Pauses the graph and waits for the decision of a human recruiter.
    
    Args:
        state: Current state of the graph, with the suggested assessment.
        
    Returns:
        State update with the received decision.
    """

    decisao = interrupt({"parecer_sugerido": state["parecer_sugerido"]})
    return{"decisao_humana": decisao}

def processar_aprovacao(state: EstadoTriagem) -> dict:
    """Proceeds with the process after a positive approval.
    
    Args:
        state: Current state of the graph.
        
    Returns:
        Empty dictionary: this node does not change the state.
    """

    
    print(f"--> [Sucesso] - Processando a aprovação do caso: {state['caso']}")
    return{}

def processar_rejeicao(state: EstadoTriagem) -> dict:
    """Proceeds with the process after a negative approval.
    
    Args:
        state: Current state of the graph.
            
    Returns:
        Empty dictionary: this node does not change the state.
    """
    
    print(f"--> [Negado] - Processando a rejeição do caso: {state['caso']}")
    return{}

def rotear_decisao(state: EstadoTriagem) -> Literal["processar_aprovacao", "processar_rejeicao"]:
    """Chooses the next node according to the recruiter's decision.

    Args:
        state: Graph state, with the human decision already filled in.

    Returns:
        The name of the node that should run next.

    Raises:
        ValueError: If the decision is neither "homologado" nor "rejeitado".
    """
    
    decisao = state["decisao_humana"]
    if decisao == "homologado":
        return "processar_aprovacao"
    if decisao == "rejeitado":
        return "processar_rejeicao"
    raise ValueError(f"Decisão inválida: {decisao}")



grafo = StateGraph(EstadoTriagem)
grafo.add_node("gerar_parecer", gerar_parecer)
grafo.add_node("aguardar_homologacao", aguardar_homologacao)
grafo.add_node("processar_aprovacao", processar_aprovacao)
grafo.add_node("processar_rejeicao", processar_rejeicao)

grafo.add_edge(START, "gerar_parecer")
grafo.add_edge("gerar_parecer", "aguardar_homologacao")

grafo.add_conditional_edges("aguardar_homologacao", rotear_decisao)

grafo.add_edge("processar_aprovacao", END)
grafo.add_edge("processar_rejeicao", END)

def executar_caso(app, thread_id: str, decisao: str) -> None:
    """Runs a case until the pause and resumes with the given decision.

    Args:
        app: Compiled graph.
        thread_id: Execution identifier in the checkpointer.
        decisao: "homologado" or "rejeitado".
    """
    config = {"configurable": {"thread_id": thread_id}}


    # 1st call: runs until interrupt() and pauses
    resultado = app.invoke({"caso": "Dev backend Python"}, config=config)
    print("Parou em:", resultado["__interrupt__"])

    # 2nd call: resumes with the recruiter's decision
    final = app.invoke(Command(resume=decisao), config=config)
    print("Estado final:", final)

if __name__ == "__main__":
    app = grafo.compile(checkpointer=InMemorySaver())
    executar_caso(app, "caso-001", "rejeitado")
    executar_caso(app, "caso-002", "homologado")