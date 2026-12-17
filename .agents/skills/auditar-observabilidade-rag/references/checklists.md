# Checklists de auditoria — observabilidade de dados e RAG (CorText)

Leia só o eixo pedido. Critério de aceite = evidência executável, não intenção.

## 1. Arquitetura
- [ ] Fronteiras: Profiler (pré) × Early-Warning (pós, lê `.db`) × RAG (reativo) sem sobreposição nem buraco entre "antes" e "depois" da ingestão.
- [ ] Contrato RF24: formato/schema da radiografia JSON gravada em `st.session_state`; o que acontece no rerun/refresh do Streamlit? Há persistência/aviso de perda?
- [ ] RNF02: nenhum acoplamento com o servidor CorText (import, escrita no `.db` de produção, chamada de rede)? Grep por IPs/URLs fora de `localhost`/Ollama local.
- [ ] RNF03: nenhuma contagem/validação exata delegada ao LLM; LLM só recebe log + contexto já computado.
- [ ] Degradação: Ollama desligado, ChromaDB ausente/corrompido, embedding falhando → erro legível ou crash silencioso? Mensagem ao pesquisador não-técnico?
- [ ] Idempotência/reexecução: rodar 2× o mesmo arquivo gera o mesmo diagnóstico (exceto geração)?

Aceite: diagrama/fluxo confere com as chamadas reais no código; FR24 documentado com schema.

## 2. Engenharia de dados / Data Profiling
- [ ] Matriz 22 anomalias → RF → regra → TC01–TC22 sem RF órfão e sem anomalia sem regra.
- [ ] Cada regra: determinística?, aponta linha/coluna?, distingue bloquear (vermelho) de avisar (amarelo)?
- [ ] Controle são pareado roda junto: taxa de falso-positivo do Profiler medida/registrada?
- [ ] Limites herdados do legado superados de fato: Sniffer 4.094 B → leitura de 100 linhas; `data[:100]` → 100% das chaves JSON; teto 150.000 sentenças auditado antes do corte.
- [ ] Encoding: detecção real (codecs) vs. `errors='ignore'` disfarçado; Windows-1252/cirílico/asiático testados (TC01).
- [ ] ZIP/`zipfile`: nomes acentuados listados antes de extrair (TC08); path traversal em nomes de arquivo?
- [ ] Datas: strip (`"1998 "`), ano zero 1990, `1 d.C.` — regra própria p/ cada um (TC14–16), não um `try/except` genérico.
- [ ] Dimensões Wang marcadas na Tabela de RF batem com a regra implementada?

Aceite: TC01–22 executáveis com entrada, esperado e saída registrados; H1 ≥80% computável a partir deles.

## 3. Pipeline RAG
- [ ] Fonte única da verdade: o índice é construído de `forum_corpus.md`+guia oficial gerados dos mesmos dados auditados (RNF04)? Contagem/hash de tópicos na ingestão × no dataset público.
- [ ] Chunking por tópico: fronteiras preservam título/resolução do Staff? Tópico longo é dividido? overlap? Metadados por chunk (id do tópico, URL/data, autor Staff?) p/ citação retornável.
- [ ] Embeddings: modelo, dimensão, normalização, língua (PT/FR/EN multilíngue?) fixados e registrados — ⧗ se ausentes.
- [ ] Índice: ChromaDB persistido onde? distância (cosseno declarada), recriação do zero reprodutível por um comando.
- [ ] Consulta: top-k, limiar/escore mínimo, query = log puro ou log+radiografia (RF24)? Há rerank/filtro por formato/semelhança lexical? Se não há, está assumido?
- [ ] Montagem do contexto: ordem, truncamento pela janela do modelo, separação log × trechos × radiografia (para o modelo não confundir fontes).
- [ ] Ancoragem: *system prompt* real no código proíbe inventar menu/parâmetro e manda declarar incerteza sem cobertura? A resposta cita o(s) tópico(s) recuperado(s)?
- [ ] Abstenção fora de cobertura: escore baixo → comportamento definido (avisar "sem evidência") em vez de gerar igual?
- [ ] Atualização: tópico novo do fórum entra reindexando, sem reprogramar regra (a justificativa de parcimônia do TCC)?

Aceite: pipeline roda ponta a ponta a partir de repo limpo; cada chunk recuperável até o tópico-fonte.

## 4. LLM local (Ollama)
- [ ] Modelo + quantização + versão fixados em config (`assistant_config.yaml`?), não "Llama 3 ou similar" solto.
- [ ] Temperatura/seed declarados e iguais no A/B (T=0,1); `num_ctx` cabe log+top-k+radiografia sem truncar silenciosamente?
- [ ] Latência/RAM/CPU medidos na máquina de teste e registrados (⧗ até lá); tempo-limite e retry da chamada REST?
- [ ] Resposta vazia/erro do Ollama tratado (fallback legível), sem traceback cru para o pesquisador.
- [ ] Reprodutibilidade: outro pesquisador, com o mesmo lock de versões, obtém diagnósticos comparáveis?

## 5. Observabilidade do próprio assistente
- [ ] Log estruturado por estágio (profilar → early-warning → retrieve → prompt → generate) com timestamp, RF/TC acionado, escore top-k, modelo/parâmetros.
- [ ] Correlação: dá para reconstruir, meses depois, por que um diagnóstico foi dado? (quais chunks, qual prompt, qual radiografia)
- [ ] Métricas mínimas: taxa de detecção por anomalia (H1), recall@k/MRR no hold-out, alucinação de interface (H2), latência p50/p95 por estágio.
- [ ] Drift: fórum cresce, CorText/plataforma muda → reindexação e revalidação previstas? Alerta de escore médio caindo?
- [ ] Privacidade do log (RNF01 na prática): log/radiografia contêm trecho do corpus do pesquisador? Onde ficam, por quanto tempo, vão para algum serviço externo? Revisão/expurgo antes de compartilhar?
- [ ] Ferramentas candidatas (LangSmith/Langfuse/Phoenix etc.) só entram se locais/self-hosted; comparar com log estruturado simples antes de adotar — custo de complexidade p/ uma companion app.

## 6. Avaliação H1/H2
- [ ] **Contaminação (P0 se presente):** os 20 chamados do A/B estão fora da base vetorial consultada na condição RAG (hold-out por tópico)? Se estão dentro, H2 não mede generalização.
- [ ] Juiz cego ao grupo, gabarito = resposta real do Staff, rubrica 0–2×3 aplicada por ≥2 juízes ou com checagem de concordância?
- [ ] Retrieval avaliado à parte: o chunk da resolução real estava no top-k? Se não, a falha é de retrieval, não de geração.
- [ ] Mesmas condições: mesmo modelo, T, prompt-base; só muda a presença dos trechos (+radiografia, declarada).
- [ ] Variância: geração local não é determinística mesmo a T baixa — rodadas repetidas? Reportar média/faixa, não 1 execução.
- [ ] H1: denominador claro (22 casos? 44 com controles?), falso-positivo conta contra?, limiar 80% pré-fixado (já está) e não ajustado post-hoc.
- [ ] Oficina UFBA: questionário mede autonomia percebida sem induzir resposta; N e recrutamento registrados.

## 7. Ferramentas (manter/trocar com critério)
Critérios do TCC: aberto · reprodutível · local · sem custo de licença/token. Para cada ferramenta:
| Ferramenta | Papel | Alternativa séria | Critério decisivo | Custo de troca |
Aplicar a: Ollama (vs. llama.cpp/vLLM local), ChromaDB (vs. sqlite-vec/FAISS — corpus é pequeno: ~298 tópicos), Streamlit (vs. Gradio/CLI — lembrar: `session_state` frágil), Pandas (manter: determinístico, RNF03). Exija prova (latência@corpus, RAM) p/ troca; "mais moderno" não é evidência. Confira pinning (`requirements` com versões), licença e manutenção.

## 8. Reprodutibilidade & defesa (banca)
- [ ] Parâmetros que a banca perguntará num lugar só: embeddings, chunk/overlap, top-k/limiar, modelo/quantização Ollama, T/seed, contexto, system prompt exato, RAM/CPU — hoje ⧗ no Cap. 5.
- [ ] Números repetidos (resumo × caps. × slides): `298`, `66,4%`, `81,0%`, `58,4%` rastreáveis à tabela/dados do Apêndice B; recomputar se o dataset estiver no repo.
- [ ] Figuras 3–5: reais ou placeholder? Se placeholder, corpo não pode tratá-las como evidência de tela funcionando.
- [ ] `.bib` × citações: nenhuma citação sem entrada; nenhum autor citado que não sustente a afirmação.
- [ ] Link público do repositório do sistema + passo-a-passo "rode do zero" testado por outra pessoa/máquina.
