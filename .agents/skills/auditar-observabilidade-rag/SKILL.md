---
name: auditar-observabilidade-rag
description: "Auditar, como especialista em observabilidade de dados e RAG, a arquitetura, a engenharia e as ferramentas do Assistente de Observabilidade Sociotécnica do CorText Manager (Profiler determinístico, Early-Warning SQLite e Log Explainer & RAG local com Ollama+ChromaDB/Streamlit). Use SEMPRE que o usuário pedir auditoria, revisão, diagnóstico, avaliação de qualidade, riscos, lacunas ou 'o que falta fechar' sobre esse sistema — mesmo que ele fale só de um pedaço: pipeline RAG, chunking, embeddings, top-k, prompt, avaliação H1/H2, fault injection, dataset do fórum, logs, métricas, escolha/troca de ferramenta (Ollama, ChromaDB, Streamlit, Pandas), ou confronto entre o que o TCC afirma (RF01–24, RNF01–04, Caps. 4–6) e o que o código/dados realmente mostram. Não use para escrever o TCC nem montar slides — para isso há skills próprias."
---

# Auditar observabilidade de dados e RAG — CorText Manager

Audite como engenheiro(a) sênior de dados/IA: cético quanto a afirmações,
generoso quanto a hipóteses, sempre ancorado em evidência do repositório.
O produto é um **relatório de auditoria acionável** (não um elogio, não uma
reescrita do TCC): o que está declarado, o que está implementado, o que foi
verificado, o que falta — e o que fazer primeiro.

## 0. O sistema sob auditoria (mapa de referência)

Três estágios + memória de sessão, como *companion app* local e desacoplada
do servidor do CorText (nunca audite como se devesse modificar o legado):

| Estágio | Papel | Requisitos | Natureza |
|---|---|---|---|
| 1. *Pre-Flight Data Profiler* | Inspeção do arquivo bruto pré-envio (UTF-8, delimitadores, IDs, datas, cabeçalhos) com semáforo | RF01, RF03–06, RF08, RF10–12, RF14–22 | Determinística (Python/Pandas/re) — **sem LLM** |
| 2. *Early-Warning Parser* | Audita o `.db` SQLite pós-ingestão (tabelas vazias, matriz zerada) | RF23 | Determinística (`sqlite3`) |
| 3. *Log Explainer & RAG* | Log/traceback → diagnóstico ancorado no fórum+guia oficial | RF02, RF07, RF09, RF13, RF24 | RAG local: ChromaDB + Ollama |
| Orquestrador | `st.session_state` guarda a radiografia do Profiler como "Prompt Oculto de Contexto" | RF24 | Streamlit |

Restrições estruturantes — toda recomendação deve respeitá-las ou justificar
explicitamente a exceção: **RNF01** local/privacidade (Ollama, sem nuvem),
**RNF02** companion desacoplado, **RNF03** determinístico primeiro (LLM só
no log), **RNF04** base vetorial com paridade 100% aos dados públicos
(`forum_topics.csv/.json`, `forum_corpus.md`).

Validação declarada: **H1** — Profiler detecta ≥80% do *Corpus de Falhas
Controladas* (TC01–TC22, 1 anomalia/arquivo + controle são pareado);
**H2** — Teste A/B, 20 chamados reais do Staff, mesmo modelo local a T=0,1,
vanilla × com-RAG, julgado vs. gabarito do Staff (0–2 em causa raiz,
alucinação de interface, acionabilidade; total 0–6/caso). + oficina UFBA.

## 1. Inventariar evidência ANTES de opinar

Nunca audite de memória nem da descrição do usuário. Nesta ordem:

1. Rode o inventário determinístico (não pula esta etapa):
   ```powershell
   python .agents/skills/auditar-observabilidade-rag/scripts/inventario_auditoria.py --raiz . --saida auditoria/inventario.md
   ```
   Ele lista: artefatos do sistema presentes/ausentes neste repo, imagens
   referenciadas × existentes, placeholders/pendências, citações sem entrada
   no `.bib`, ocorrências de RF/RNF/H1/H2/anomalias, e estado git.
2. Leia as fontes primárias pertinentes ao escopo pedido — para auditoria
   completa: `metadata.yaml` (resumo/números), `content/04_metodologia.md`,
   `content/05_desenvolvimento.md` (RF/RNF, arquitetura, TC01–TC22, A/B),
   `content/06_resultados.md`, `content/apendice_a_*.md` (anomalias 1–22) e
   `apendice_b_*.md` (dataset do fórum). Leia também, se existirem no
   working tree ou em repo irmão indicado pelo usuário: `extract_forum.py`,
   `build_vector_db.py`, `data_quality_profiler.py`,
   `early_warning_sqlite.py`, `rag_log_explainer.py`, `app_assistant.py`,
   `assistant_config.yaml`, `requirements*.txt`/`pyproject.toml`.
3. Anote para cada afirmação relevante: **onde** está escrita (`path:line`),
   e o que a sustentaria (arquivo, dado, teste, log).
4. `git log --oneline -10` + `git status --short`: inferir versão/estado.

> Neste repo (TCC) o código do assistente pode não estar presente — ele é
> descrito nos Capítulos 4–6. Isso NÃO é defeito por si só: classifique como
> "declarado, não verificável aqui" e exija o artefato para subir o veredito.

## 2. Regra de evidência (classifique tudo)

Cada item auditado recebe exatamente um status — nunca misture:

- ✅ **Verificado** — evidência executável conferida (arquivo lido, teste
  rodado, contagem recomputada, vector DB inspecionado).
- 🔄 **Implementado, não verificado** — código existe, mas sem teste/log.
- 📝 **Declarado** — só consta no texto (TCC, README, comentário).
- ⧗ **Pendente** — marcado no próprio trabalho (`[Nota de elaboração…]`,
  placeholder, "a preencher") ou parâmetro necessário ausente.
- ❌ **Contradição** — texto × código/dados divergem (cite os dois lados).
- ⚠ **Risco** — funciona, mas frágil (ver Seção 4).

Nunca invente parâmetro que o repo não fixa: modelo de embeddings, tamanho
de chunk/overlap, top-k, limiar de similaridade, modelo/quantização Ollama,
contexto de entrada, temperatura além do declarado, RAM/CPU medidos, texto
exato do *system prompt*. Se faltar → ⧗ + onde deve ser registrado. Nunca
invente número (%, N, latência, recall) — recompute ou marque ⧗.

## 3. Eixos de auditoria

Escolha os eixos pelo pedido; auditoria completa = todos. Checklists,
métricas e armadilhas detalhadas em `references/checklists.md` — leia o
eixo correspondente antes de auditar.

1. **Arquitetura** — fronteiras dos 3 estágios, acoplamento via
   `session_state` (RF24), violação de RNF02/RNF03, ponto único de falha,
   contrato entre Profiler→RAG (formato da radiografia JSON).
2. **Engenharia de dados / DQ** — matriz anomalia→RF→regra→TC (22×24):
   cobertura, determinismo da regra, falsos-positivos no controle são,
   formatos (CSV/RIS/WOS/JSON/XML/ZIP/XLS/PDF/HTML), coerências com as
   dimensões de Wang citadas.
3. **Pipeline RAG** — ingestão/paridade com a fonte (RNF04), chunking por
   tópico, metadados, embeddings, índice/distância, consulta
   (top-k, limiar, rerank?), montagem do prompt, ancoragem/citação,
   abstenção fora de cobertura, vazamento de dados sensíveis no prompt/log.
4. **LLM local** — modelo/quantização/versão fixados?, temperatura/seed,
   janela de contexto, latência e consumo medidos, *system prompt*
   restritivo real ou só declarado, reprodutibilidade entre máquinas.
5. **Observabilidade do próprio assistente** — aqui o sistema é o objeto,
   não só o tema: logs estruturados por estágio, correlação
   Profiler→`.db`→RAG, métricas (detecção, recuperação, latência, tokens),
   rastro para reproduzir um diagnóstico, alertas — e privacidade dos logs
   (log de erro pode conter trecho do corpus sigiloso do pesquisador).
6. **Avaliação (H1/H2)** — desenho experimental: pareamento dos TCs,
   gabaritos, cegamento do juiz, **contaminação** (tópico de teste presente
   na base vetorial que o RAG consulta → recall trivial), métricas de
   retrieval separadas das de geração, variância entre execuções.
7. **Ferramentas** — critérios explícitos (local, open-weights, custo,
   reprodutível — os 4 filtros do TCC) aplicados a cada escolha
   (Ollama/ChromaDB/Streamlit/Pandas): manter/trocar só com evidência
   comparativa, nunca por moda. Inclui versionamento/pinning e licença.
8. **Reprodutibilidade & escrita** — números do resumo/capítulos conferem
   com os dados (`298 tópicos`, `66,4%`, `81,0%`…), figuras/tabelas citadas
   existem e são reais (não placeholder), referências usadas × `.bib`,
   parâmetros que a banca perguntará registrados em um só lugar.

## 4. Armadilhas que esta auditoria deve caçar ativamente

- **Contaminação do Teste A/B:** se os 20 chamados avaliados estão no
  `forum_corpus.md` indexado, o RAG "recupera a resposta" — exige hold-out.
- **Recall sem juiz cego:** quem julga 0–2 conhece o grupo? Há 2º juiz?
- **Grounding fantasma:** prompt diz "só use os trechos", mas nada no código
  impede invenção de menu/parâmetro — procure a trava, não a frase.
- **Paridade RNF04 quebrada:** `build_vector_db.py` lê um `.md` gerado de
  outra versão dos dados? Hash/contagem conferidos?
- **Determinismo vazando para o LLM:** contagem exata (bytes, delimitadores,
  datas) sendo feita pelo modelo em vez de Pandas (viola RNF03).
- **Session state como arquitetura:** RF24 em `st.session_state` some no
  rerun/refresh do Streamlit — o diagnóstico perde o contexto sem aviso?
- **Log que vaza corpus:** traceback + radiografia enviados a log externo/
  telemetria violam RNF01 na prática.
- **Métrica de retrieval ausente:** avaliar só a resposta final esconde se
  o erro foi recuperar mal ou gerar mal — exija `recall@k`/MRR no hold-out.
- **Placeholder travestido de resultado:** figura de tela, número ou tabela
  "provisórios" citados no corpo como se fossem finais.

## 5. Formato obrigatório do relatório

Salve em `auditoria/<escopo>-<aaaa-mm-dd>.md` (salvo pedido contrário) e
resuma na conversa. Estrutura exata:

```markdown
# Auditoria — <escopo>
> Data · fontes lidas (path:line) · inventário: auditoria/inventario.md
> Veredito em 1 frase + status geral (✅/🔄/📝/⧗ por eixo)

## 1. Mapa declarado × implementado × verificado
| Item (RF/RNF/componente/parâmetro) | Declarado em | Evidência encontrada | Status |
## 2. Achados
| ID | Severidade (P0 bloqueia defesa/validade · P1 risco real · P2 melhoria) |
| Eixo | Evidência (path:line ou comando+saída) | Impacto | Recomendação concreta | Como verificar a correção |
## 3. Matriz de rastreabilidade (quando o escopo incluir RF/TC)
Anomalia → RF → regra/código → TC → resultado medido (ou ⧗)
## 4. Parâmetros e artefatos faltantes (⧗)
O que registrar, onde, e por que a banca/a invalidação depende disso
## 5. Plano priorizado
P0 → P1 → P2, cada item com artefato de saída verificável (teste, log, tabela)
## 6. Perguntas para o autor
Só o que o repo não responde — nunca o que já está no texto
```

Severidade com critério: **P0** = invalida H1/H2, viola RNF01–04, ou a
banca derruba na defesa; **P1** = degrada confiabilidade/reprodutibilidade;
**P2** = qualidade/eficiência. Todo achado P0/P1 precisa de evidência
citável — "acho que" vira pergunta na Seção 6, não achado.

## 6. Verificação antes de entregar

- [ ] Inventário rodado e citado; nenhum arquivo afirmado sem ter sido lido.
- [ ] Todo número do relatório recomputado ou marcado ⧗ com a fonte.
- [ ] Nenhum parâmetro inventado (embeddings/chunk/top-k/quant./prompt).
- [ ] Cada eixo do escopo com status próprio; contradições com os dois lados citados.
- [ ] Contaminação do A/B e paridade RNF04 explicitamente checadas (ou ⧗).
- [ ] Recomendações compatíveis com RNF01–04 ou exceção justificada.
- [ ] Seção 6 só com perguntas não respondíveis pelo repo.
- [ ] Relatório salvo em `auditoria/` e resumo de ≤10 linhas na conversa.

## 7. Colaboração

Auditoria é conversa, não laudo único: entregue o relatório, destaque os
3 achados que mais mudam o projeto e pergunte qual eixo aprofundar ou qual
correção implementar primeiro. Se o usuário trouxer o repo do código do
assistente, re-rode o inventário nele e suba os status 📝→🔄/✅ conforme a
evidência — nunca por confiança.
