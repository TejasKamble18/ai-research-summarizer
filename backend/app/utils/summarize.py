import os
from typing import List, Dict

from ..config import OPENAI_API_KEY

_SYSTEM_PROMPT = '''You are an expert research assistant.
Summarize the key findings across the provided papers into a concise brief (120–200 words).
Cite papers inline like [1], [2] corresponding to the order given. Avoid marketing fluff; be precise.'''

def _abstractive_with_openai(query: str, papers: List[Dict]) -> str:
    from openai import OpenAI
    client = OpenAI(api_key=OPENAI_API_KEY)
    # Construct message with numbered sources
    sources_block = "\n".join(
        [f"[{i+1}] {p['title']} — {', '.join(p['authors'][:3])}" for i, p in enumerate(papers)]
    )
    abstracts = "\n\n".join([f"[{i+1}] {p['abstract']}" for i, p in enumerate(papers)])

    messages = [
        {"role": "system", "content": _SYSTEM_PROMPT},
        {"role": "user", "content": f"Topic: {query}\n\nSources:\n{sources_block}\n\nAbstracts:\n{abstracts}"}
    ]

    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0.2,
        max_tokens=350,
        messages=messages,
    )
    return completion.choices[0].message.content.strip()

def _extractive_fallback(papers: List[Dict]) -> str:
    # Very simple extractive heuristic: pick the first 2–3 most informative abstracts (by length)
    top = sorted(papers, key=lambda p: len(p.get("abstract","")), reverse=True)[:3]
    bullets = [f"- {p['title']} — {p['abstract'][:220]}..." for p in top if p.get("abstract")]
    if not bullets:
        return "No abstracts available to summarize."
    return "Key findings (extractive fallback):\n" + "\n".join(bullets)

def summarize_papers(query: str, papers: List[Dict]) -> str:
    if OPENAI_API_KEY:
        try:
            return _abstractive_with_openai(query, papers)
        except Exception as e:
            # fall back if rate limit / auth issues
            return _extractive_fallback(papers) + f"\n\n(Note: OpenAI summarization failed; used fallback. Error: {e})"
    else:
        return _extractive_fallback(papers)
