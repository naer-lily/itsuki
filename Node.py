from __future__ import annotations
from typing import Protocol
from pydantic import BaseModel
    
class BookMeta(BaseModel):
    pass

class BookDto:
    meta: BookMeta
    chapter: ChapterDto

class Book:
    def __init__(self, book_url: str):
        self._book_url = book_url
        
    async def meta(self) -> BookMeta:
        pass
        
    async def children(self) -> list[Chapter]:
        pass
         
class ChapterMeta(BaseModel):
    pass

    
class Chapter:
    def __init__(self, chapter_url: str, parent: Book):
        self._chapter_url = chapter_url
        self._parent = parent
        
    async def meta(self) -> ChapterMeta:
        pass
        
    async def children(self) -> list[None]:
        return []
    
    