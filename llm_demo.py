""" 
LLM Data Pipeline (typique) 
- Collecte (URLs) -> texte brut 
- Nettoyage -> texte propre 
- Chunking -> blocs de taille fixe (en caractères) 
- Export JSONL -> dataset prêt fine-tuning / RAG 

Auteur: IBRAHIMI BALAID (exemple pédagogique) 
""" 

from __future__ import annotations 
import re 
import json 
from dataclasses import dataclass 
from datetime import datetime 
from typing import List, Dict, Optional 

# (Optionnel) pour vraie collecte web 
try: 
    import requests 
    from bs4 import BeautifulSoup 
except ImportError: 
    requests = None 
    BeautifulSoup = None 


# ----------------------------- 
# 1) Configuration 
# ----------------------------- 
@dataclass 
class PipelineConfig: 
    chunk_size: int = 700          # taille d'un chunk (caractères) 
    chunk_overlap: int = 120       # recouvrement entre chunks 
    min_chunk_len: int = 200       # ignorer chunks trop courts 
    timeout_sec: int = 10          # timeout requêtes HTTP 
    user_agent: str = "LLMDataPipeline/1.0" 


# ----------------------------- 
# 2) Collecte (simulée ou réelle) 
# ----------------------------- 
def fetch_text_from_url(url: str, cfg: PipelineConfig) -> str: 
    """ 
    Version réelle (si requests/bs4 installés) : 
    - télécharge la page 
    - extrait le texte principal 
    """ 
    if requests is None or BeautifulSoup is None: 
        raise RuntimeError( 
            "Dépendances manquantes. Installe: pip install requests beautifulsoup4" 
        ) 

    headers = {"User-Agent": cfg.user_agent} 
    r = requests.get(url, headers=headers, timeout=cfg.timeout_sec) 
    r.raise_for_status() 

    soup = BeautifulSoup(r.text, "html.parser") 

    # Enlève scripts/styles 
    for tag in soup(["script", "style", "noscript"]): 
        tag.decompose() 

    # Texte brut 
    text = soup.get_text(separator=" ") 
    return text 


def fetch_text_simulated(url: str) -> str: 
    """ 
    Version simulée (pour TP / démo) : renvoie du contenu fictif selon l'URL. 
    """ 
    simulated_pages = { 
        "https://ibra-sec.com": """ 
        Bienvenue sur Ibra-Sec. Ce site présente des notions de cybersécurité réseau, 
        audit de configuration, bonnes pratiques (SSH, DNS, HTTP), durcissement, 
        et prévention des vulnérabilités OWASP. 
        """, 
        "https://llm-data.org": """ 
        LLM-Data explique comment préparer un dataset d'entraînement: 
        collecte, nettoyage (HTML), normalisation, chunking, création JSONL 
        et ajout de métadonnées (source, date, id). 
        """, 
    } 
    # Clean up the key matching slightly for robustness
    clean_url = url.strip().replace("`", "")
    return simulated_pages.get(clean_url, f"Contenu simulé par défaut pour {url}.") 


# ----------------------------- 
# 3) Nettoyage du texte 
# ----------------------------- 
def clean_text(raw: str) -> str: 
    """ 
    Nettoyage classique : 
    - supprime espaces multiples 
    - supprime caractères parasites 
    - normalise lignes 
    """ 
    if not raw: 
        return "" 

    text = raw 

    # Remplace certains caractères invisibles 
    text = text.replace("\u00a0", " ")  # espace insécable 

    # Supprime URLs brutes (optionnel) 
    text = re.sub(r"https?://\S+", "", text) 

    # Garde lettres/nombres/ponctuation de base, retire le bruit extrême 
    text = re.sub(r"[^\w\sÀ-ÿ.,;:!?()'\"-]", " ", text) 

    # Normalisation espaces 
    text = re.sub(r"\s+", " ", text).strip() 
    return text 


# ----------------------------- 
# 4) Découpage en chunks 
# ----------------------------- 
def chunk_text(text: str, cfg: PipelineConfig) -> List[str]: 
    """ 
    Chunking simple basé sur caractères + overlap. 
    (En vrai, on peut faire token-based chunking, mais ceci suffit pour un TP.) 
    """ 
    if not text: 
        return [] 

    chunks = [] 
    start = 0 
    n = len(text) 

    while start < n: 
        end = min(start + cfg.chunk_size, n) 
        chunk = text[start:end].strip() 

        if len(chunk) >= cfg.min_chunk_len: 
            chunks.append(chunk) 

        # Avance avec overlap 
        start = end - cfg.chunk_overlap 
        if start < 0: 
            start = 0 
        if start >= n: 
            break 

        # Sécurité: éviter boucle infinie si paramètres mauvais 
        if cfg.chunk_overlap >= cfg.chunk_size: 
            raise ValueError("chunk_overlap doit être < chunk_size") 

    return chunks 


# ----------------------------- 
# 5) Formatage en JSONL 
# ----------------------------- 
def build_jsonl_entries(url: str, chunks: List[str]) -> List[Dict]: 
    """ 
    Chaque chunk devient une entrée JSONL. 
    Pour l'entraînement, on stocke: 
    - id 
    - source_url 
    - created_at 
    - text 
    """ 
    entries = [] 
    now = datetime.utcnow().isoformat() + "Z" 

    for i, ch in enumerate(chunks, start=1): 
        entry = { 
            "id": f"{slugify(url)}_chunk_{i:03d}", 
            "source_url": url, 
            "created_at": now, 
            "text": ch 
        } 
        entries.append(entry) 

    return entries 


def slugify(s: str) -> str: 
    s = s.lower() 
    s = re.sub(r"https?://", "", s) 
    s = re.sub(r"[^a-z0-9]+", "_", s) 
    return s.strip("_") 


def write_jsonl(path: str, entries: List[Dict]) -> None: 
    with open(path, "w", encoding="utf-8") as f: 
        for e in entries: 
            f.write(json.dumps(e, ensure_ascii=False) + "\n") 


# ----------------------------- 
# 6) Pipeline principale 
# ----------------------------- 
def run_pipeline( 
    urls: List[str], 
    output_path: str = "llm_dataset_ready.jsonl", 
    simulate: bool = True, 
    cfg: Optional[PipelineConfig] = None 
) -> Dict: 
    cfg = cfg or PipelineConfig() 
    all_entries: List[Dict] = [] 
    stats = { 
        "urls_total": len(urls), 
        "urls_processed": 0, 
        "chunks_total": 0, 
        "output": output_path 
    } 

    for url in urls: 
        # 1) Collecte 
        raw = fetch_text_simulated(url) if simulate else fetch_text_from_url(url, cfg) 

        # 2) Nettoyage 
        cleaned = clean_text(raw) 

        # 3) Chunking 
        chunks = chunk_text(cleaned, cfg) 

        # 4) Format JSONL 
        entries = build_jsonl_entries(url, chunks) 

        all_entries.extend(entries) 
        stats["urls_processed"] += 1 
        stats["chunks_total"] += len(entries) 

    # 5) Sauvegarde 
    write_jsonl(output_path, all_entries) 
    return stats 


# ----------------------------- 
# 7) Exécution (exemple) 
# ----------------------------- 
if __name__ == "__main__": 
    urls = [ 
        "https://ibra-sec.com", 
        "https://llm-data.org" 
    ] 

    config = PipelineConfig( 
        chunk_size=500, 
        chunk_overlap=80, 
        min_chunk_len=120 
    ) 

    report = run_pipeline( 
        urls=urls, 
        output_path="llm_dataset_ready.jsonl", 
        simulate=True,  # mets False pour vraie collecte web 
        cfg=config 
    ) 

    print("✅ Pipeline exécutée avec succès !") 
    print("Résumé :", report) 
    print("Fichier généré :", report["output"])