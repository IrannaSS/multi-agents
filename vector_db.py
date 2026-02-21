"""
Vector Database Handler using ChromaDB
Manages conversation storage, retrieval, and semantic search
"""
from typing import List, Dict, Optional, Tuple
from datetime import datetime
import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
from logger import logger
from config import config


class VectorDatabase:
    """Manages conversation history with semantic search capabilities"""
    
    def __init__(self):
        """Initialize ChromaDB and embedding model"""
        logger.info("Initializing Vector Database...")
        
        # Initialize ChromaDB
        self.client = chromadb.PersistentClient(
            path=str(config.CHROMADB_PATH),
            settings=Settings(
                anonymized_telemetry=False,
                allow_reset=True
            )
        )
        
        # Get or create collection
        self.collection = self.client.get_or_create_collection(
            name="conversations",
            metadata={"hnsw:space": "cosine"}
        )
        
        # Initialize embedding model
        logger.info(f"Loading embedding model: {config.EMBEDDING_MODEL}")
        self.embedder = SentenceTransformer(config.EMBEDDING_MODEL)
        
        logger.info(f"Vector Database initialized. Total conversations: {self.collection.count()}")
    
    def embed_text(self, text: str) -> List[float]:
        """Convert text to embedding vector"""
        embedding = self.embedder.encode(text, convert_to_numpy=True)
        return embedding.tolist()
    
    def store_conversation(
        self,
        query: str,
        answer: str,
        pipeline: str,
        metadata: Optional[Dict] = None
    ) -> str:
        """
        Store a conversation in the vector database
        
        Args:
            query: User's original query
            answer: System's response
            pipeline: "WEB" or "CODE"
            metadata: Additional metadata (sources, URLs, etc.)
        
        Returns:
            Conversation ID
        """
        try:
            # Do not store clearly failed/generated-error answers in the DB
            if not answer or not str(answer).strip():
                logger.warning("Not storing empty answer in vector DB")
                return None

            lowered = str(answer).lower()
            error_indicators = ["error generating", "ollama api error", "error:", "timed out", "cannot connect to ollama"]
            if any(ind in lowered for ind in error_indicators):
                logger.warning("Not storing answer that looks like an error in vector DB")
                return None
            # Generate unique ID
            conv_id = f"conv_{datetime.now().strftime('%Y%m%d_%H%M%S_%f')}"
            
            # Embed the query
            query_embedding = self.embed_text(query)
            
            # Prepare metadata
            conv_metadata = {
                "pipeline": pipeline,
                "timestamp": datetime.now().isoformat(),
                **(metadata or {})
            }

            # Sanitize metadata: remove keys with empty lists or None values
            cleaned = {}
            removed_keys = []
            for k, v in conv_metadata.items():
                if v is None:
                    removed_keys.append(k)
                    continue
                if isinstance(v, list) and len(v) == 0:
                    removed_keys.append(k)
                    continue
                cleaned[k] = v

            if removed_keys:
                logger.debug(f"Removed empty metadata keys before storing: {removed_keys}")

            conv_metadata = cleaned
            
            # Store in ChromaDB
            self.collection.add(
                ids=[conv_id],
                embeddings=[query_embedding],
                documents=[answer],
                metadatas=[{
                    "query": query,
                    **conv_metadata
                }]
            )
            
            logger.info(f"Stored conversation: {conv_id} ({pipeline} pipeline)")
            return conv_id
            
        except Exception as e:
            logger.error(f"Error storing conversation: {e}")
            raise
    
    def search_similar(
        self,
        query: str,
        n_results: int = 3
    ) -> List[Dict]:
        """
        Search for similar past conversations

        Args:
            query: Current user query
            n_results: Number of results to return

        Returns:
            List of similar conversations with similarity scores
        """
        try:
            # If DB is empty, return immediately
            total = self.collection.count()
            if total == 0:
                return []

            # Ensure at least 1 result is requested and no more than collection size
            requested = max(1, int(n_results))
            requested = min(requested, total)

            # Embed the query
            query_embedding = self.embed_text(query)
            
            # Search ChromaDB
            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=requested,
                include=["documents", "metadatas", "distances"]
            )
            
            if not results["ids"][0]:
                return []
            
            # Format results
            similar_conversations = []
            for i, conv_id in enumerate(results["ids"][0]):
                # Convert distance to similarity (cosine distance -> cosine similarity)
                similarity = 1 - results["distances"][0][i]
                
                similar_conversations.append({
                    "id": conv_id,
                    "query": results["metadatas"][0][i].get("query", ""),
                    "answer": results["documents"][0][i],
                    "similarity": similarity,
                    "pipeline": results["metadatas"][0][i].get("pipeline", ""),
                    "timestamp": results["metadatas"][0][i].get("timestamp", "")
                })
            
            return similar_conversations
            
        except Exception as e:
            logger.error(f"Error searching similar conversations: {e}")
            return []
    
    def check_cache(self, query: str) -> Optional[Dict]:
        """
        Check if query exists in cache (≥90% similarity)
        
        Args:
            query: User query to check
        
        Returns:
            Cached response if found, None otherwise
        """
        try:
            similar = self.search_similar(query, n_results=1)
            
            if similar and similar[0]["similarity"] >= config.CACHE_SIMILARITY_THRESHOLD:
                logger.info(f"🎯 Cache HIT! Similarity: {similar[0]['similarity']:.2%}")
                return similar[0]
            
            logger.info(f"Cache miss. Best similarity: {similar[0]['similarity']:.2%}" if similar else "Cache miss. No previous conversations.")
            return None
            
        except Exception as e:
            logger.error(f"Error checking cache: {e}")
            return None
    
    def get_context(self, query: str, n_results: int = 2) -> List[Dict]:
        """
        Get relevant context from past conversations (70-90% similarity)
        
        Args:
            query: Current query
            n_results: Number of context items to return
        
        Returns:
            List of relevant past conversations
        """
        try:
            similar = self.search_similar(query, n_results=n_results)
            
            # Filter for context range (70-90% similarity)
            context = [
                conv for conv in similar
                if config.CONTEXT_SIMILARITY_THRESHOLD <= conv["similarity"] < config.CACHE_SIMILARITY_THRESHOLD
            ]
            
            if context:
                logger.info(f"Found {len(context)} relevant context items")
            
            return context
            
        except Exception as e:
            logger.error(f"Error getting context: {e}")
            return []
    
    def get_stats(self) -> Dict:
        """Get database statistics"""
        try:
            total = self.collection.count()
            return {
                "total_conversations": total,
                "collection_name": self.collection.name,
                "embedding_model": config.EMBEDDING_MODEL,
                "db_path": str(config.CHROMADB_PATH)
            }
        except Exception as e:
            logger.error(f"Error getting stats: {e}")
            return {}
    
    def clear_database(self):
        """Clear all conversations (use with caution!)"""
        try:
            self.client.delete_collection("conversations")
            self.collection = self.client.get_or_create_collection(
                name="conversations",
                metadata={"hnsw:space": "cosine"}
            )
            logger.warning("Database cleared!")
        except Exception as e:
            logger.error(f"Error clearing database: {e}")
            raise

    def remove_error_conversations(self) -> int:
        """
        Remove conversations that look like error responses (e.g., contain Ollama errors or timeouts).

        Returns:
            Number of conversations removed
        """
        try:
            # Try to fetch all documents
            all_docs = self.collection.get(include=["ids", "documents", "metadatas"])
            ids = all_docs.get("ids", [[]])[0]
            docs = all_docs.get("documents", [[]])[0]

            if not ids:
                logger.info("No conversations found to scan for errors.")
                return 0

            to_delete = []
            error_indicators = ["ollama api error", "error generating", "timed out", "model requires more system memory", "cannot connect to ollama"]

            for cid, doc in zip(ids, docs):
                text = (doc or "").lower()
                if any(ind in text for ind in error_indicators):
                    to_delete.append(cid)

            if not to_delete:
                logger.info("No error-like conversations found.")
                return 0

            # Delete identified conversations
            self.collection.delete(ids=to_delete)
            logger.info(f"Removed {len(to_delete)} error-like conversations from the DB")
            return len(to_delete)

        except Exception as e:
            logger.error(f"Error removing error conversations: {e}")
            return 0
