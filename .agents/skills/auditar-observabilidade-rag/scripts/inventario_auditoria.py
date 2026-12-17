#!/usr/bin/env python3
"""Inventário determinístico para auditoria do Assistente de Observabilidade (CorText).

Varre a raiz do repo e emite Markdown: artefatos do sistema presentes/ausentes,
imagens referenciadas x existentes, placeholders/pendências, citações sem
entrada no .bib, cobertura textual de RF/RNF/H1/H2/anomalias e estado do git.
Uso: python inventario_auditoria.py [--raiz .] [--saida auditoria/inventario.md]
Somente stdlib. Não modifica nada além do arquivo de saída, se pedido.
"""
import argparse, re, subprocess, sys
from pathlib import Path

ARTEFATOS = ["extract_forum.py", "build_vector_db.py", "data_quality_profiler.py",
             "early_warning_sqlite.py", "rag_log_explainer.py", "app_assistant.py",
             "assistant_config.yaml", "requirements.txt", "pyproject.toml",
             "forum_topics.csv", "forum_topics_full.json", "forum_corpus.md"]
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", ".agents"}
TEXT_SUFFIXES = {".md", ".py", ".yaml", ".yml", ".tex", ".txt", ".bib", ".ps1", ".sty", ".cls"}


def iter_files(root: Path):
    for p in root.rglob("*"):
        if p.is_file() and not any(part in SKIP_DIRS for part in p.relative_to(root).parts):
            yield p


def git(root: Path, *args):
    try:
        r = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, timeout=20)
        return (r.stdout or "").strip()
    except Exception as e:  # git ausente etc. não pode derrubar a auditoria
        return f"(indisponível: {e})"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raiz", default=".")
    ap.add_argument("--saida", default="")
    args = ap.parse_args()
    root = Path(args.raiz).resolve()
    files = list(iter_files(root))
    by_name = {}
    for p in files:
        by_name.setdefault(p.name, []).append(p.relative_to(root).as_posix())

    # texto agregado (com teto por arquivo p/ repos grandes)
    corpus = {}
    for p in files:
        if p.suffix.lower() in TEXT_SUFFIXES:
            try:
                corpus[p.relative_to(root).as_posix()] = p.read_text(encoding="utf-8", errors="ignore")[:2_000_000]
            except OSError:
                pass
    all_text = "\n".join(corpus.values())

    out = ["# Inventário de auditoria (gerado por inventario_auditoria.py)", "",
           f"Raiz: `{root}` · arquivos varridos: {len(files)} · arquivos de texto lidos: {len(corpus)}", "",
           "## Artefatos do sistema (presente = encontrado em qualquer subpasta)", "",
           "| Artefato | Status | Caminho(s) |", "|---|---|---|"]
    for a in ARTEFATOS:
        hits = by_name.get(a, [])
        # forum_* podem nao estar neste repo (TCC) - presenca em texto nao conta como arquivo
        out.append(f"| `{a}` | {'✅ presente' if hits else '⧗ ausente'} | {', '.join(hits) if hits else '—'} |")

    # imagens referenciadas em md/tex x existentes
    img_refs = set(re.findall(r"\]\(([^)]+\.(?:png|jpg|jpeg|pdf|svg))\)", all_text, re.I))
    img_refs |= set(re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", all_text))
    existing = {p.relative_to(root).as_posix() for p in files}
    out += ["", "## Imagens referenciadas × existentes", "",
            "| Referência | Existe? |", "|---|---|"]
    for ref in sorted(img_refs):
        norm = ref.replace("\\", "/")
        found = norm in existing or any(e.endswith("/" + Path(norm).name) for e in existing)
        out.append(f"| `{ref}` | {'✅' if found else '❌ NÃO encontrada'} |")
    if not img_refs:
        out.append("| (nenhuma referência) | — |")

    # placeholders / pendências
    pats = {"placeholder": r"placeholder", "nota de elaboração": r"Nota de elaboração",
            "a preencher/preencher": r"[Pp]REENCHER|a preencher", "TODO/FIXME/XXX": r"\b(TODO|FIXME|XXX)\b"}
    out += ["", "## Pendências textuais (ocorrências)", "", "| Padrão | Ocorrências | Arquivos |", "|---|---:|---|"]
    for label, pat in pats.items():
        hits = [(f, len(re.findall(pat, t))) for f, t in corpus.items() if re.search(pat, t)]
        out.append(f"| {label} | {sum(n for _, n in hits)} | {', '.join(f for f, _ in hits) or '—'} |")

    # citações [@chave] / \cite{chave} sem entrada no bib
    bib_keys = set()
    for f, t in corpus.items():
        if f.endswith(".bib"):
            bib_keys |= set(re.findall(r"@\w+\s*\{\s*([^,\s]+)", t))
    cited = set(re.findall(r"\[@([A-Za-z0-9_:\-]+)", all_text))
    cited |= {c.strip() for m in re.findall(r"\\cite[tp]?\*?(?:\[[^\]]*\])?\{([^}]+)\}", all_text) for c in m.split(",")}
    missing = sorted(c for c in cited if c not in bib_keys and "..." not in c)
    out += ["", "## Citações × bibliografia", "",
            f"- Chaves citadas: {len(cited)} · entradas no(s) .bib: {len(bib_keys)}",
            f"- ⚠ Citadas sem entrada no .bib: {missing or 'nenhuma'}", ""]

    # cobertura RF/RNF/H
    out += ["## Cobertura textual de requisitos/hipóteses", "",
            "| Código | Mencões no texto |", "|---|---:|"]
    def count(pat):
        return len(re.findall(pat, all_text))

    for i in range(1, 25):
        code = f"RF{i:02d}"
        out.append(f"| {code} | {count(chr(92) + 'b' + code + chr(92) + 'b')} |")
    for i in range(1, 5):
        code = f"RNF{i:02d}"
        out.append(f"| {code} | {count(chr(92) + 'b' + code + chr(92) + 'b')} |")
    for h in ("H1", "H2"):
        out.append(f"| {h} | {count(chr(92) + 'b' + h + chr(92) + 'b')} |")
    for i in range(1, 23):
        code = f"TC{i:02d}"
        out.append(f"| {code} | {count(chr(92) + 'b' + code + chr(92) + 'b')} |")

    # parâmetros críticos do RAG mencionados?
    out += ["", "## Parâmetros críticos do RAG/LLM mencionados no texto", "",
            "| Parâmetro | Mencões | Observação |", "|---|---:|---|"]
    params = [("modelo de embeddings", r"embedding", "nome+dimensão devem estar fixos, não só a palavra"),
              ("chunking/tamanho de chunk", r"chunk", "tamanho/overlap fixos?"),
              ("top-k", r"top[- ]?k", "valor fixo?"), ("similaridade/limiar", r"similaridade|limiar|threshold", "distância e corte fixos?"),
              ("Ollama/modelo LLM", r"ollama", "modelo+quantização fixos?"),
              ("system prompt", r"system prompt", "texto exato no código?"),
              ("temperatura", r"temperatura|\\$T\\s*=", "valor e seed?"),
              ("ChromaDB", r"chroma", "persistência/coleção fixadas?")]
    for label, pat, obs in params:
        out.append(f"| {label} | {len(re.findall(pat, all_text, re.I))} | {obs} |")

    out += ["", "## Git", "", "```", git(root, "log", "--oneline", "-10"), "```", "",
            "Status:", "```", git(root, "status", "--short") or "(limpo)", "```", ""]
    report = "\n".join(out)
    if args.saida:
        dest = Path(args.saida)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(report, encoding="utf-8")
        print(f"Inventário salvo em {dest}")
    else:
        sys.stdout.write(report)


if __name__ == "__main__":
    main()
