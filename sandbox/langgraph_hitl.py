"""Sandbox exploratório: Human-in-the-Loop com LangGraph.
"""
from typing import TypedDict, Literal
from langgraph.graph import StateGraph, START, END
from langgraph.types import interrupt, Command
from langgraph.checkpoint.memory import InMemorySaver

class EstadoTriagem(TypedDict):
    """Estado compartilhado entre os nós do grafo."""

    caso: str
    parecer_sugerido: str
    decisao_humana: str

def gerar_parecer(state: EstadoTriagem) -> dict:
    """Gera um parecer mockado (a chamada real ao LLM entra aqui no sistema real).
    
    Args:
        state: Estado atual do grafo.
        
    Returns:
        Atualização do estado com o parecer sugerido.
    """
    
    return {"parecer_sugerido": f"Sugestão: apto (índice 82%) para o caso '{state['caso']}'"}

def aguardar_homologacao(state: EstadoTriagem) -> dict:
    """Pausa o grafo e aguarda a decisão de um recrutador humano.
    
    Args:
        state: Estado atual do grafo, com o parecer sugerido.
        
    Returns:
        Atualização do estado com a decisão recebida.
    """

    decisao = interrupt({"parecer_sugerido": state["parecer_sugerido"]})
    return{"decisao_humana": decisao}

def processar_aprovacao(state: EstadoTriagem) -> dict:
    """Da o prosseguimento no processo após a homologação positiva.
    
    Args:
        state: Estado atual do grafo.
        
    Returns:
        Dicionário vazio: este nó não altera o estado.
    """

    
    print(f"--> [Sucesso] - Processando a aprovação do caso: {state['caso']}")
    return{}

def processar_rejeicao(state: EstadoTriagem) -> dict:
    """Da o prosseguimento no processo após a homologação negativa.
    
    Args:
        state: Estado atual do grafo.
            
    Returns:
        Dicionário vazio: este nó não altera o estado.
    """
    
    print(f"--> [Negado] - Processando a rejeição do caso: {state['caso']}")
    return{}

def rotear_decisao(state: EstadoTriagem) -> Literal["processar_aprovacao", "processar_rejeicao"]:
    """Escolhe o próximo nó conforme a decisão do recrutador.
    Args:
        state: Estado do grafo, com a decisão humana já preenchida.

    Returns:
        O nome do nó que deve rodar em seguida.

    Raises:
        ValueError: Se a decisão não for "homologado" nem "rejeitado".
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
    """Roda um caso até a pausa e retoma com a decisão informada.

    Args:
        app: Grafo compilado.
        thread_id: Identificador da execução no checkpointer.
        decisao: "homologado" ou "rejeitado".
    """
    config = {"configurable": {"thread_id": thread_id}}


    # 1ª chamada: roda até o interrupt() e pausa
    resultado = app.invoke({"caso": "Dev backend Python"}, config=config)
    print("Parou em:", resultado["__interrupt__"])

    # 2ª chamada: retoma com a decisão do recrutador
    final = app.invoke(Command(resume=decisao), config=config)
    print("Estado final:", final)

if __name__ == "__main__":
    app = grafo.compile(checkpointer=InMemorySaver())
    executar_caso(app, "caso-001", "rejeitado")
    executar_caso(app, "caso-002", "homologado")