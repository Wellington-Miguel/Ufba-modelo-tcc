# Inventário de auditoria (gerado por inventario_auditoria.py)

Raiz: `C:\Users\welli\Documents\UFBA\tcc\Ufba-modelo-tcc` · arquivos varridos: 55 · arquivos de texto lidos: 34

## Artefatos do sistema (presente = encontrado em qualquer subpasta)

| Artefato | Status | Caminho(s) |
|---|---|---|
| `extract_forum.py` | ⧗ ausente | — |
| `build_vector_db.py` | ⧗ ausente | — |
| `data_quality_profiler.py` | ⧗ ausente | — |
| `early_warning_sqlite.py` | ⧗ ausente | — |
| `rag_log_explainer.py` | ⧗ ausente | — |
| `app_assistant.py` | ⧗ ausente | — |
| `assistant_config.yaml` | ⧗ ausente | — |
| `requirements.txt` | ⧗ ausente | — |
| `pyproject.toml` | ⧗ ausente | — |
| `forum_topics.csv` | ⧗ ausente | — |
| `forum_topics_full.json` | ⧗ ausente | — |
| `forum_corpus.md` | ⧗ ausente | — |

## Imagens referenciadas × existentes

| Referência | Existe? |
|---|---|
| `images/arquitetura_assistente.png` | ✅ |
| `images/fig.png` | ❌ NÃO encontrada |
| `images/figura1_decomposicao.png` | ✅ |
| `images/figura2_ranking_formatos.png` | ✅ |
| `images/figura3_dependencia_staff.png` | ✅ |
| `images/figura4_status_chamados.png` | ✅ |
| `images/figura5_dispersao_kruskal.png` | ✅ |
| `images/figura6_persistencia.png` | ✅ |
| `images/nome_do_arquivo.png` | ❌ NÃO encontrada |
| `images/sua_foto.png` | ❌ NÃO encontrada |
| `images/tela_profiler_placeholder.png` | ✅ |
| `images/tela_rag_placeholder.png` | ✅ |
| `logo_ufba.png` | ✅ |
| `{{caminho` | ❌ NÃO encontrada |

## Pendências textuais (ocorrências)

| Padrão | Ocorrências | Arquivos |
|---|---:|---|
| placeholder | 26 | generate_diagrams.py, main.tex, apresentacao/roteiro-apresentacao-tcc.md, auditoria/inventario.md, content/05_desenvolvimento.md |
| nota de elaboração | 16 | main.tex, content/04_metodologia.md, content/05_desenvolvimento.md, content/06_resultados.md, content/07_conclusao.md |
| a preencher/preencher | 13 | main.tex, apresentacao/roteiro-apresentacao-tcc.md, auditoria/inventario.md, content/05_desenvolvimento.md |
| TODO/FIXME/XXX | 3 | auditoria/inventario.md |

## Citações × bibliografia

- Chaves citadas: 36 · entradas no(s) .bib: 82
- ⚠ Citadas sem entrada no .bib: ["'.join(chaves)", 'Chave', 'Chave1', 'Chave2', 'Chave2020', "{{'", '{{chave', "{{corpo.lstrip('@')"]

## Cobertura textual de requisitos/hipóteses

| Código | Mencões no texto |
|---|---:|
| RF01 | 19 |
| RF02 | 7 |
| RF03 | 10 |
| RF04 | 5 |
| RF05 | 5 |
| RF06 | 9 |
| RF07 | 7 |
| RF08 | 9 |
| RF09 | 7 |
| RF10 | 9 |
| RF11 | 8 |
| RF12 | 9 |
| RF13 | 7 |
| RF14 | 9 |
| RF15 | 5 |
| RF16 | 5 |
| RF17 | 5 |
| RF18 | 6 |
| RF19 | 5 |
| RF20 | 5 |
| RF21 | 5 |
| RF22 | 7 |
| RF23 | 8 |
| RF24 | 15 |
| RNF01 | 17 |
| RNF02 | 11 |
| RNF03 | 6 |
| RNF04 | 12 |
| H1 | 49 |
| H2 | 48 |
| TC01 | 12 |
| TC02 | 3 |
| TC03 | 3 |
| TC04 | 3 |
| TC05 | 3 |
| TC06 | 3 |
| TC07 | 3 |
| TC08 | 3 |
| TC09 | 3 |
| TC10 | 3 |
| TC11 | 4 |
| TC12 | 3 |
| TC13 | 3 |
| TC14 | 3 |
| TC15 | 3 |
| TC16 | 3 |
| TC17 | 3 |
| TC18 | 3 |
| TC19 | 3 |
| TC20 | 3 |
| TC21 | 3 |
| TC22 | 11 |

## Parâmetros críticos do RAG/LLM mencionados no texto

| Parâmetro | Mencões | Observação |
|---|---:|---|
| modelo de embeddings | 15 | nome+dimensão devem estar fixos, não só a palavra |
| chunking/tamanho de chunk | 14 | tamanho/overlap fixos? |
| top-k | 6 | valor fixo? |
| similaridade/limiar | 11 | distância e corte fixos? |
| Ollama/modelo LLM | 73 | modelo+quantização fixos? |
| system prompt | 9 | texto exato no código? |
| temperatura | 4 | valor e seed? |
| ChromaDB | 15 | persistência/coleção fixadas? |

## Git

```
aa018a6 docs: reestrutura TCC conforme revisao V2 da orientadora, atualiza epigrafe e notas
a1d0e0e docs: atualiza resumo, abstract e formato de referÃªncia do autor
dfe99ba fix: correcoes de delimitadores, formatacao de secoes e ajustes tipograficos
495cd90 fix: update document layout and formatting according to EDUFBA guidelines
fd19ef5 feat: reestrutura monografia em 7 capitulos e corrige compilacao LaTeX/Overleaf
35651c7 first commit
```

Status:
```
?? .agents/
?? apresentacao/
?? auditoria/
```
