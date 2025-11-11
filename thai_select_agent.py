from agno.models.groq import Groq
from agno.agent import Agent
from agno.db.sqlite import SqliteDb
from agno.knowledge.knowledge import Knowledge
from agno.vectordb.chroma import ChromaDb
from dotenv import load_dotenv
from local_embedder import LocalHFEmbedderAdapter
import asyncio


class ThaiSelectAgent:
    def __init__(self):
        self.name = "Thai Select Agent"
        self.db = SqliteDb(session_table="agent_sessions", db_file="tmp/agent.db")
        load_dotenv()


    def get_groq_model(self) -> Groq:
        """
        Initializes and returns an instance of the Groq model client.
        
        Returns:
            Groq: An initialized Groq model client object configured to use 
            the 'llama-3.1-8b-instant' model.
        """
        return Groq("llama-3.1-8b-instant")
    

    def create_knowledge_base(self) -> Knowledge | None:
        """
        Creates and returns a Knowledge base instance using ChromaDB as the vector database
        and a Custom embedder.
        
        Returns:
            Knowledge: An initialized Knowledge base object configured with ChromaDB 
            and a local HuggingFace embedder.
        """
        try:
            knowledge = Knowledge(
                name="Basic SDK Knowledge Base",
                description="Agno 2.0 Knowledge Implementation with ChromaDB",
                vector_db=ChromaDb(
                    collection="vectors",
                    path="tmp/chromadb",
                    persistent_client=True,
                    embedder=LocalHFEmbedderAdapter()
                ),
                
            )
            return knowledge
        except Exception as e:
            print(f"Create Knowledge Error occurred: {str(e)}")

        return None
    
    def create_agent(self, model: Groq, knowledge: Knowledge) -> Agent | None:
        """
        Creates and returns an Agent instance configured with the provided model and knowledge base.
        
        Args:
            model (Groq): The Groq model client to be used by the agent.
            knowledge (Knowledge): The knowledge base to be used by the agent.
        
        Returns:
            Agent: An initialized Agent object configured with the provided model and knowledge base.
        """
        try:
            agent = Agent(knowledge=knowledge, model=model, db=self.db)
            return agent
        
        except Exception as e:
            print(f"Create Agent Error occurred: {str(e)}")

        return None

    def debug_print_chunks(self, knowledge, query: str, limit: int = 3):
        """Helper to show retrieved chunks for debugging"""

        print(f"\nDebug: Searching for '{query}'")
        chunks = knowledge.search(query)
        print(f"Found {len(chunks) if chunks else 0} chunks")
        for i, chunk in enumerate(chunks, 1):
            print(f"\n--- Chunk {i} ---")
            print(getattr(chunk, "content", str(chunk))[:500])
        return chunks

    def run(self, query: str):
        model = self.get_groq_model()
        knowledge = self.create_knowledge_base()
        if knowledge is None:
            print("Failed to create knowledge base.")
            return
        
        agent = self.create_agent(model, knowledge)
        if agent is None:
            print("Failed to create agent.")
            return
        
        asyncio.run(
            knowledge.add_content_async(
                name="Recipes",
                url="https://agno-public.s3.amazonaws.com/recipes/ThaiRecipes.pdf",
                metadata={"doc_type": "recipe_book"}            
            )
        )
        agent.print_response(query, markdown=True, stream=True)
        print("*" * 50)
        
    
if __name__ == "__main__":
    thai_agent = ThaiSelectAgent()
    thai_agent.run("Can you suggest a recipe for Som Tum?")