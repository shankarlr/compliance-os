"""Core RAG Pipeline for Compliance OS - No external DB dependencies"""
import os
import hashlib
from pathlib import Path
from typing import List, Dict, Any, Optional


class SimpleTextSplitter:
    """Simple text splitter"""
    
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
    
    def split_text(self, text: str) -> List[str]:
        if len(text) <= self.chunk_size:
            return [text]
        chunks = []
        start = 0
        while start < len(text):
            end = start + self.chunk_size
            chunks.append(text[start:end])
            start = end - self.chunk_overlap
            if start < 0:
                start = 0
        return chunks


class SimpleDocument:
    def __init__(self, page_content: str, metadata: Dict[str, Any] = None):
        self.page_content = page_content
        self.metadata = metadata or {}


class InMemoryStore:
    def __init__(self):
        self.collections: Dict[str, List[Dict[str, Any]]] = {}

    def create_collection(self, name: str):
        if name not in self.collections:
            self.collections[name] = []

    def add(self, collection_name: str, documents: List[str], ids: List[str], metadatas: List[Dict]):
        if collection_name not in self.collections:
            self.create_collection(collection_name)
        for i, doc in enumerate(documents):
            self.collections[collection_name].append({
                'id': ids[i] if i < len(ids) else f"{collection_name}_{i}",
                'text': doc,
                'metadata': metadatas[i] if i < len(metadatas) else {}
            })

    def query(self, collection_name: str, query: str, n_results: int = 5) -> Dict[str, Any]:
        collection = self.collections.get(collection_name, [])
        if not collection:
            return {"documents": [], "metadatas": [], "distances": []}
        query_lower = query.lower()
        scored = []
        for item in collection:
            text_lower = item['text'].lower()
            words = query_lower.split()
            matches = sum(1 for w in words if w in text_lower)
            score = matches / len(words) if words else 0
            scored.append((score, item))
        scored.sort(key=lambda x: x[0], reverse=True)
        top_results = scored[:n_results]
        return {
            "documents": [r[1]['text'] for r in top_results],
            "metadatas": [r[1]['metadata'] for r in top_results],
            "distances": [1.0 - r[0] for r in top_results]
        }

    def get_collection_stats(self, collection_name: str) -> Dict[str, Any]:
        collection = self.collections.get(collection_name, [])
        return {"name": collection_name, "count": len(collection)}


class ComplianceRAG:
    def __init__(self, persist_directory: str = "./data/chroma_db"):
        self.persist_directory = persist_directory
        os.makedirs(persist_directory, exist_ok=True)
        self.text_splitter = SimpleTextSplitter(chunk_size=1000, chunk_overlap=200)
        self.store = InMemoryStore()

    def load_document(self, file_path: str) -> List[SimpleDocument]:
        ext = Path(file_path).suffix.lower()
        try:
            if ext == '.pdf':
                return self._load_pdf(file_path)
            elif ext == '.docx':
                return self._load_docx(file_path)
            else:
                return self._load_text(file_path)
        except Exception as e:
            return [SimpleDocument(f"Error loading {file_path}: {e}", {"source": file_path})]

    def _load_text(self, file_path: str) -> List[SimpleDocument]:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        return [SimpleDocument(content, {"source": os.path.basename(file_path)})]

    def _load_pdf(self, file_path: str) -> List[SimpleDocument]:
        try:
            from pypdf import PdfReader
            reader = PdfReader(file_path)
            docs = []
            for i, page in enumerate(reader.pages):
                text = page.extract_text()
                if text:
                    docs.append(SimpleDocument(text, {"source": os.path.basename(file_path), "page": i}))
            return docs
        except ImportError:
            return self._load_text(file_path)

    def _load_docx(self, file_path: str) -> List[SimpleDocument]:
        try:
            from docx import Document as DocxDocument
            doc = DocxDocument(file_path)
            content = "\n".join([p.text for p in doc.paragraphs])
            return [SimpleDocument(content, {"source": os.path.basename(file_path)})]
        except ImportError:
            return self._load_text(file_path)

    def split_documents(self, documents: List[SimpleDocument]) -> List[SimpleDocument]:
        split_docs = []
        for doc in documents:
            chunks = self.text_splitter.split_text(doc.page_content)
            for chunk in chunks:
                split_docs.append(SimpleDocument(chunk, doc.metadata.copy()))
        return split_docs

    def add_documents(self, collection_name: str, documents: List[SimpleDocument], metadata: Dict = None) -> int:
        self.store.create_collection(collection_name)
        chunks = self.split_documents(documents)
        texts = [doc.page_content for doc in chunks]
        ids = [hashlib.md5((doc.page_content + str(i)).encode()).hexdigest() for i, doc in enumerate(chunks)]
        metadatas = []
        for i, doc in enumerate(chunks):
            meta = {"source": doc.metadata.get("source", "unknown"), "chunk_id": i}
            if metadata:
                meta.update(metadata)
            metadatas.append(meta)
        self.store.add(collection_name, texts, ids, metadatas)
        return len(chunks)

    def query(self, collection_name: str, query: str, n_results: int = 5) -> Dict[str, Any]:
        return self.store.query(collection_name, query, n_results)

    def get_collection_stats(self, collection_name: str) -> Dict[str, Any]:
        return self.store.get_collection_stats(collection_name)
