from typing import Annotated

from fastapi import Query


DEFAULT_PAGE_SIZE = 20
MAX_PAGE_SIZE = 100
MAX_PAGE_OFFSET = 10_000


PageLimit = Annotated[
    int,
    Query(
        ge=1,
        le=MAX_PAGE_SIZE,
        description="Maximum number of records to return.",
    ),
]


PageOffset = Annotated[
    int,
    Query(
        ge=0,
        le=MAX_PAGE_OFFSET,
        description="Number of records to skip.",
    ),
]