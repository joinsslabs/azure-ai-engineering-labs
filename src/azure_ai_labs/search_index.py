"""Index definition: keyword, vector and semantic ranking over the same chunks."""

from azure.search.documents.indexes.models import (
    HnswAlgorithmConfiguration,
    SearchableField,
    SearchField,
    SearchFieldDataType,
    SearchIndex,
    SemanticConfiguration,
    SemanticField,
    SemanticPrioritizedFields,
    SemanticSearch,
    SimpleField,
    VectorSearch,
    VectorSearchProfile,
)

EMBEDDING_DIMENSIONS = 1536  # text-embedding-3-small


def build_index(name: str) -> SearchIndex:
    text = SearchFieldDataType.STRING
    return SearchIndex(
        name=name,
        fields=[
            SimpleField(name="id", type=text, key=True),
            SimpleField(name="source", type=text, filterable=True, facetable=True),
            SearchableField(name="heading", type=text),
            SearchableField(name="content", type=text),
            SearchField(
                name="embedding",
                type=SearchFieldDataType.Collection(SearchFieldDataType.SINGLE),
                searchable=True,
                hidden=True,
                vector_search_dimensions=EMBEDDING_DIMENSIONS,
                vector_search_profile_name="default",
            ),
        ],
        vector_search=VectorSearch(
            algorithms=[HnswAlgorithmConfiguration(name="hnsw")],
            profiles=[VectorSearchProfile(name="default", algorithm_configuration_name="hnsw")],
        ),
        semantic_search=SemanticSearch(
            configurations=[
                SemanticConfiguration(
                    name="default",
                    prioritized_fields=SemanticPrioritizedFields(
                        title_field=SemanticField(field_name="heading"),
                        content_fields=[SemanticField(field_name="content")],
                    ),
                )
            ]
        ),
    )
