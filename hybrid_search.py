from rank_bm25 import BM25Okapi
from embeddings import model


class HybridSearch:

    def __init__(self, collection):

        self.collection = collection

        self.documents = []
        self.metadata = []
        self.bm25 = None

        self.load_documents()


    def load_documents(self):

        results = self.collection.get(
            include=["documents", "metadatas"]
        )

        self.documents = results.get("documents", []) or []
        self.metadata = results.get("metadatas", []) or []

        if self.documents:

            tokenized_documents = [
                document.lower().split()
                for document in self.documents
            ]

            self.bm25 = BM25Okapi(tokenized_documents)


    def vector_search(self, query, top_k=5):

        query_embedding = model.encode(query).tolist()

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=min(
                top_k,
                self.collection.count()
            )
        )

        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]
        distances = results.get("distances", [[]])[0]

        search_results = []

        for document, metadata, distance in zip(
            documents, metadatas, distances
        ):

            search_results.append({
                "text": document,
                "metadata": metadata,
                "score": 1 / (1 + distance)
            })

        return search_results


    def keyword_search(self, query, top_k=5):

        if not self.documents or self.bm25 is None:
            return []

        tokenized_query = query.lower().split()

        scores = self.bm25.get_scores(tokenized_query)

        ranked_indices = sorted(
            range(len(scores)),
            key=lambda index: scores[index],
            reverse=True
        )

        search_results = []

        for index in ranked_indices[:top_k]:

            if scores[index] > 0:

                search_results.append({
                    "text": self.documents[index],
                    "metadata": self.metadata[index],
                    "score": float(scores[index])
                })

        return search_results


    def search(self, query, top_k=5):

        vector_results = self.vector_search(query, top_k)
        keyword_results = self.keyword_search(query, top_k)

        combined_results = {}

        for result in vector_results + keyword_results:

            text = result["text"]

            if text not in combined_results:

                combined_results[text] = result

            else:

                combined_results[text]["score"] += result["score"]

        final_results = sorted(
            combined_results.values(),
            key=lambda item: item["score"],
            reverse=True
        )

        return final_results[:top_k]