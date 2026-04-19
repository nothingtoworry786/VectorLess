from typing import List,Dict
def chunk_text(text:str,chunk_size:int=1000,overlap:int=20)->List[str]:
    words=text.split()
    chunks=[]
    for i in range(0,len(words),chunk_size-overlap):
        chunk=words[i:i+chunk_size]
        chunks.append(' '.join(chunk))
    return chunks

def chunk_documents(documents:List[Dict],chunk_size:int=100,overlap:int=20)->List[Dict]:
    chunked_docs=[]
    for doc in documents:
        chunked_docs.append({
            "id":doc["id"],
            "text":chunk_text(doc["text"]),
            "source":doc.get("source",""),
            "tags":doc.get("tags",[])
        })
    return chunked_docs










