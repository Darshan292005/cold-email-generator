import uuid
from pathlib import Path

import chromadb
import pandas as pd


class Portfolio:
    def __init__(self, file_path="data/my_portfolio.csv"):
        if not Path(file_path).exists():
            raise FileNotFoundError(
                f"Portfolio CSV not found: {file_path}"
            )

        self.data = pd.read_csv(file_path)

        required_columns = {"TechStack", "Links"}
        if not required_columns.issubset(self.data.columns):
            raise ValueError(
                "Portfolio CSV must contain TechStack and Links columns."
            )

        self.data = self.data.dropna(subset=["TechStack", "Links"])

        self.chroma_client = chromadb.PersistentClient(
            path="./vectorstore"
        )

        self.collection = self.chroma_client.get_or_create_collection(
            name="portfolio"
        )

    def load_portfolio(self):
        if self.collection.count() == 0:
            for _, row in self.data.iterrows():
                self.collection.add(
                    documents=[str(row["TechStack"])],
                    metadatas=[{"links": str(row["Links"])}],
                    ids=[str(uuid.uuid4())]
                )

    def query_links(self, skills):
        count = self.collection.count()

        if count == 0:
            return []

        results = self.collection.query(
            query_texts=[skills],
            n_results=min(2, count)
        )

        return [
            item["links"]
            for group in results.get("metadatas", [])
            for item in group
            if item and item.get("links")
        ]
