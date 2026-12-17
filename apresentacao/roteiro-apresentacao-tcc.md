# ROTEIRO COMPLETO DE APRESENTAÇÃO — Assistente de Observabilidade Sociotécnica (TCC · UFBA)

> **Arquivo gerado pela skill** `.agents/skills/criar-roteiro-apresentacao-tcc/SKILL.md` (criada via skill-creator).
> **Produto deste arquivo:** roteiro slide a slide para uma IA (PowerPoint/Copilot, Gamma, Canva, Google Slides) ou um humano montar a apresentação. **Não é o `.pptx`** — cole o *Prompt-mestre* (§9) na IA de slides.
> **Fontes lidas e conferidas para este roteiro:** `metadata.yaml`, `main.tex`, `content/01_introducao.md` … `07_conclusao.md`, `content/apendice_a_*.md`, `content/apendice_b_*.md`, `references.bib` (31 chaves), `images/` (11 arquivos), `git log` (HEAD `aa018a6 docs: reestrutura TCC conforme revisao V2 da orientadora…`).

---

## 0. Como usar este roteiro (leia antes de gerar qualquer slide)

| Item | Decisão deste roteiro |
|---|---|
| **Formato presumido** | Aula/defesa **completa: 39 slides principais ≈ 45–55 min** |
| **Versão curta (defesa 20–30 min)** | Só os slides marcados **★** (24 slides ≈ 25–30 min) |
| **Slides de backup** | B1–B8 (§8): só aparecem se a banca/a plateia perguntar |
| **Público presumido** | Banca examinadora + colegas de SI/computação **não especialistas** em CorText, RAG ou STS — por isso cada conceito tem definição simples + analogia |
| **Ritmo** | 1 slide ≈ 60–90 s de fala. Divisores = pausa/respiro |
| **Regra de fidelidade** | ⧗ **PENDENTE** = dado ainda não existe no TCC (placeholder/protocolo). **Nunca** deixar a IA de slides inventar esse número; preencher só com o valor real medido (ver §6, Slide 37, e checklist §10) |
| **Convenções** | ✅ concluído · 🔄 em execução · ⏳ planejado/protocolo · 🖼 placeholder/provisório |

**Frase de abertura sugerida ao gerar os slides (cole este aviso no topo do prompt):**
> "Monte a apresentação EXATAMENTE slide a slide conforme este roteiro. Mantenha os textos de tela enxutos (não cole parágrafos), respeite cores, imagens reais do repositório e animações indicadas. Onde estiver escrito ⧗ PENDENTE, deixe um campo editável visível [PREENCHER: …] — não invente valores."

---

## 1. Mapa do TCC em uma página (a "espinha" da aula)

| Cap. (arquivo) | Título no TCC | Ideia em 1 frase | Slides |
|---|---|---|---|
| **1** `01_introducao.md` | Introdução | O que é o CorText, por que importar dados dói, 3 conceitos, pergunta e objetivos | 4–10 |
| **2** `02_contexto_e_problema.md` | A Plataforma CorText Manager e a Caracterização do Problema | Como funciona hoje, 2 modos de falha e a prova empírica: **66,4%** do fórum é problema de importação | 12–17 |
| **3** `03_revisao.md` | Fundamentação Teórica e Trabalhos Relacionados | Qualidade de Dados, RAG local e STS explicam *por que* a solução é como é; lacuna na literatura | 19–24 |
| **4** `04_metodologia.md` | Metodologia | Premissas, **H1/H2**, escopo, 6 etapas, ferramentas, cronograma | 26–28 |
| **5** `05_desenvolvimento.md` | Desenvolvimento | 22 anomalias do código legado → requisitos (RF01–24/RNF01–04) → arquitetura em 3 módulos → protocolo de testes | 30–34 |
| **6** `06_resultados.md` | Resultados e Discussão | Resultados empíricos ✅ + custo cognitivo (p<0,001) ✅; resultados experimentais H1/H2 ⧗ | 35–37 |
| **7** `07_conclusao.md` | Conclusão | 4 contribuições, limitações, 4 trabalhos futuros | 38–39 |
| **Ap. A/B** | Diagnóstico das 22 anomalias · Dicionário do dataset | Detalhe técnico para backup/perguntas | B1–B2 |

**Mensagem-tese (repita na capa, na pergunta e no fecho):** *quando a plataforma esconde o erro para proteger o servidor, o pesquisador perde os dados sem saber — o assistente abre a caixa-preta só na hora da falha, no computador dele, sem tocar no servidor do CorText.*

---

## 2. Design system global (vale para TODOS os slides)

### 2.1 Paleta (hex exato — não aceitar "tons de azul" da IA)

| Uso | Hex | Onde |
|---|---|---|
| Fundo claro padrão | `#F7F9FC` | 90% dos slides |
| Texto principal / títulos | `#0B2C4A` (azul-marinho institucional) | títulos, corpo |
| Cor primária de destaque | `#0B2C4A` | capa, divisores |
| Apoio / sucesso / "certo" | `#0E7C7B` (teal) | Profiler verde, checks |
| Alerta / atenção | `#E9A426` (âmbar) | avisos, semáforo amarelo |
| Erro / perda silenciosa | `#B42318` (vermelho) | semáforo vermelho, falhas |
| Texto secundário / rodapé | `#5A6B7C` | referências, fontes |
| Dividor de capítulo | `#0B2C4A` fundo + texto `#FFFFFF` | slides 11, 18, 25, 29 |

Contraste do corpo sobre `#F7F9FC` é alto (ratio > 12:1) — manter. **Nunca** texto `#E9A426` sobre fundo claro (contraste baixo): âmbar só como preenchimento de forma com texto `#0B2C4A` dentro.

### 2.2 Tipografia e layout (16:9, 13,33" × 7,5")

- Títulos: **Montserrat Bold** (alternativa segura: Calibri Bold) 32–40 pt, `#0B2C4A`, caixa de título no topo com filete teal de 4 px à esquerda.
- Corpo: **Inter/Calibri** 24–28 pt; bullets **máx. 5 por slide, ≤ 20 palavras cada**; espaçamento entre linhas 1,15.
- Rodapé fixo em todos os slides de conteúdo (14 pt, `#5A6B7C`): `Wellington Miguel de Jesus Silva · UFBA — Instituto de Computação · Orientadora: Profa. Dra. Claudia Gama` + nº do slide à direita. Logotipo `logo_ufba_original_hd.png` **só** em capa e encerramento (slide 39), sem distorcer.
- Referência do conceito em **chip no canto inferior do miolo** (ex.: `(LATOUR, 1987)`), nunca em nota de rodapé minúscula ilegível.
- Margens: 0,6" laterais; nada colado na borda. 1 ideia por slide.

### 2.3 Acessibilidade (não negociável)

- Corpo ≥ 24 pt / rodapé ≥ 14 pt; nada de "parágrafo do TCC" colado no slide.
- Gráficos reais (`images/`) sempre com a frase-número em destaque ao lado (a plateia lê o número, não o eixo).
- Semáforo verde/amarelo/vermelho sempre acompanhado de ícone + palavra (✓ OK / ⚠ Atenção / ✕ Bloqueio) — nunca só cor (daltonismo).
- Texto sobre foto: **proibido** sem overlay escuro ≥ 60%.

### 2.4 Transições e animações (padrão)

- **Transição entre slides:** `Fade` 0,4 s (Morph só na capa→mapa, slide 1→2, para o título "voar" para o mapa).
- **Bullets:** entrada `Fade`/`Fly-In` **por clique**, um bullet por clique (build), ≤ 0,3 s. Nunca animar título, rodapé nem figura do TCC.
- **Figuras do trabalho:** `Fade` na entrada + no máximo 1 zoom suave (105%) no número-chave. Não rotacionar gráfico.
- **Proibido:** GIFs, vídeo de fundo, animações em loop, > 2 animações por slide, sons.

---

## 3. Inventário de imagens reais do repositório (`images/`)

| Arquivo (caminho exato) | O que é | Slide(s) | Situação |
|---|---|---|---|
| `images/figura1_decomposicao.png` | Decomposição 84 direto + 114 derivado = 198 (66,4%) | **16 ★** | ✅ final |
| `images/figura6_persistencia.png` | Persistência longitudinal 2014–2026 (no texto do Cap. 2 chamada "Figura 2") | **17 ★** | ✅ final — renumerar na aula |
| `images/figura2_ranking_formatos.png` | Ranking de formatos (CSV 29,8%, ZIP 28,6%, WOS 22,6%…) (no Cap. 6 chamada "Figura 6") | **35 ★** | ✅ final — renumerar |
| `images/figura3_dependencia_staff.png` | Intervenção do Staff 81,0% vs demais (no texto: "Figura 7") | **35 ★** | ✅ final — renumerar |
| `images/figura4_status_chamados.png` | Status DW Q&A: 50% abertos (no texto: "Figura 8") | **35 ★** | ✅ final — renumerar |
| `images/figura5_dispersao_kruskal.png` | Dispersão de palavras por grupo, Kruskal-Wallis (no texto: "Figura 9") | **36 ★** | ✅ final — renumerar |
| `images/fluxo_metodologico.png` | Fluxo das 6 etapas (Cap. 4) | **27 ★** | 🖼 **revisar acentos** antes (nota de elaboração §4) |
| `images/arquitetura_assistente.png` | Diagrama dos 3 módulos (Cap. 5, "Figura 3") | **32 ★** | 🖼 **provisória** (nota §5.2) — substituir pela arte definitiva |
| `images/tela_profiler_placeholder.png` | Tela do Pre-Flight Profiler | **33** | 🖼 placeholder — trocar por captura real |
| `images/tela_rag_placeholder.png` | Tela do Log Explainer & RAG | **33** | 🖼 placeholder — trocar por captura real |
| `images/figura1.png` (3,2 KB) | Arquivo pequeno, uso não documentado | — | ⚠ **não usar** sem conferir o que é |
| `logo_ufba_original_hd.png` / `logo_ufba.png` | Brasão UFBA | 1, 39 | ✅ capa/fecho |

> **Instrução à IA de slides:** a numeração "Figura N" do TCC **não** coincide com o nome do arquivo nem com a ordem da aula. Use a ordem dos slides deste roteiro e mantenha a fonte "Elaborado pelo autor a partir dos dados auditados do fórum oficial (2026)" sob cada figura real.

### Imagens de fundo gerativas (só onde o slide não tem figura do TCC)

Estilo único para todas (colar em cada prompt): *"ilustração editorial plana, fundo azul-marinho #0B2C4A com formas geométricas teal #0E7C7B e âmbar #E9A426, pesquisadores de ciências sociais diante de redes de palavras/documentos, sem texto, sem letras, sem logotipos, 16:9, minimalista, alto contraste"* — variar o miolo conforme o slide (indicado em cada bloco). **Nunca** gerar "prints de tela de software" nem "gráficos com números": tela e gráfico só os reais acima.

---

## 4. Slides principais — Capítulo 1: Introdução

### Slide 1 — Capa ★
- **Objetivo didático:** a plateia memoriza título, autor, instituição e orientadora em 5 segundos.
- **Texto na tela:**
  - UNIVERSIDADE FEDERAL DA BAHIA · Instituto de Computação · Colegiado de Sistemas de Informação
  - **Assistente de Observabilidade Sociotécnica**
  - Apoio ao diagnóstico da importação de *corpora* no CorText Manager com RAG e Análise de *Logs*
  - Wellington Miguel de Jesus Silva · Salvador · Outubro de 2026
  - Orientadora: Profa. Dra. Claudia Gama
- **Fala do apresentador (≈30 s):** "Boa sessão a todos. Sou Wellington Miguel de Jesus Silva, do Bacharelado em Sistemas de Informação da UFBA, orientado pela Profa. Dra. Claudia Gama. Vou apresentar o Assistente de Observabilidade Sociotécnica: uma ajuda para quem pesquisa em ciências sociais e trava logo na hora de importar os dados para a plataforma CorText Manager."
- **Conceito simples:** *corpus* = o conjunto de documentos/textos que o pesquisador quer analisar (artigos, patentes, notícias, entrevistas).
- **Referência (rodapé):** — (capa institucional).
- **Ligação com o trabalho:** folha de rosto (`main.tex` 90–100; `metadata.yaml` 7–14).
- **Visual / fundo:** fundo `#0B2C4A` chapado + imagem gerativa de fundo (§3) com véu escuro 70% + `logo_ufba_original_hd.png` no canto inferior esquerdo, sem esticar.
- **Cores/animação:** texto branco/`#F7F9FC`; transição de saída **Morph** para o slide 2. Nenhuma outra animação.
- **Erro comum a evitar:** IA de slides trocar título/subtítulo ou inventar nome de banca — nomes de examinadores estão `[A definir]` no TCC (`main.tex` 153–155): **não** colocar na capa.

### Slide 2 — Como esta aula percorre o TCC (mapa) ★
- **Objetivo didático:** a plateia sabe onde está em cada momento e o que vem depois.
- **Texto na tela (linha do tempo horizontal, 7 paradas):**
  - 1 Introdução → 2 O problema hoje → 3 Teoria → 4 Método → 5 Sistema → 6 Resultados → 7 Conclusão
  - "Em cada parada: conceito em linguagem simples → referência → onde isso aparece no trabalho"
- **Fala (≈45 s):** "Vou percorrer o trabalho na ordem dele, como quem conta uma história em sete atos: primeiro o que é a plataforma e onde dói (Caps. 1–2); depois os três conceitos que sustentam a solução (Cap. 3); o método e as hipóteses (Cap. 4); o sistema em si (Cap. 5); o que já foi medido e o que falta medir (Cap. 6); e por fim contribuições e futuros (Cap. 7)."
- **Conceito simples:** mapa = índice falado; ninguém se perde numa aula longa sem mapa.
- **Referência:** EDUFBA (2019) — estrutura da monografia (§5 do Cap. 1).
- **Ligação:** Cap. 1, Seção "Estrutura do Trabalho".
- **Visual:** fundo `#F7F9FC`; linha do tempo desenhada em formas (7 nós numerados, nó atual nunca destacado aqui).
- **Cores/animação:** nós `#0B2C4A`, conectores `#0E7C7B`; entrada `Fade` da esquerda para a direita, 1 clique por parada (build) — assim já ensaia o ritmo.
- **Interação:** "Guardem este mapa: no fim eu volto a ele para dizer o que ficou pronto e o que falta."
- **Erro comum:** IA transformar em tabela de sumário com nº de páginas — é mapa de aula, não sumário ABNT.

### Slide 3 — Pergunta-gancho: "se colocar números errados, saem respostas certas?" ★
- **Objetivo didático:** a plateia sente o problema antes de saber a solução (GIGO).
- **Texto na tela (só isto, grande):**
  - *"Diga-me, Sr. Babbage, se o senhor colocar na máquina os números errados, sairão as respostas certas?"*
  - — Charles Babbage, 1864 (epígrafe do TCC)
  - **Lixo entra, lixo sai — e às vezes nem lixo sai: o dado some em silêncio.**
- **Fala (≈45 s):** "Escolhi esta epígrafe de 1864 porque ela é a pergunta desta aula inteira. Quando um pesquisador social sobe um arquivo com formatação errada ao CorText, ele espera um erro claro. Às vezes recebe um banco 'vazio' sem aviso — ou pior: um banco aparentemente certo, mas com linhas apagadas. Anos depois, a ciência da computação deu nome a isso: *Garbage In, Garbage Out*. Meu trabalho é sobre dar ao pesquisador um jeito de ver esse problema antes que ele vire resultado errado."
- **Conceito simples:** GIGO (*Garbage In, Garbage Out*) = se a entrada está ruim, a saída também estará — mesmo com o programa funcionando "corretamente".
- **Referência:** BABBAGE (1864); sigla GIGO no TCC.
- **Ligação:** epígrafe (`main.tex` 180–189) + Cap. 1, Contextualização.
- **Visual:** fundo `#0B2C4A` escuro, texto branco grande à esquerda; à direita, imagem gerativa: *engrenagens/deslizamento de papéis com caracteres corrompidos (sem texto legível)*.
- **Cores/animação:** citação em branco 36 pt; a frase-final aparece por `Fade` no 2º clique, em `#E9A426` sobre fundo escuro (único uso de âmbar em texto — sobre escuro, contraste OK).
- **Interação (10 s):** "Alguém já perdeu uma planilha inteira por causa de uma vírgula a mais? É disso que estamos falando."
- **Erro comum:** encher o slide de contexto antes da citação — aqui, menos é mais.

### Slide 4 — Cap. 1 · O que é o CorText Manager ★
- **Objetivo didático:** entender quem usa, onde nasceu e por que é código aberto.
- **Texto na tela:**
  - Plataforma científica **pública e open-source**, da França (laboratório **LISIS**)
  - Para ciências sociais, humanidades digitais e estudos de ciência e tecnologia
  - Pesquisador carrega *corpora*, roda análises no navegador — **sem programar**
  - ≈ **1.190 usuários · 492 instituições · 70 países · 45 mil+ computações**
  - Código aberto no GitLab → dá para auditar e propor extensão (é o que este TCC faz)
- **Fala (≈75 s):** "O CorText Manager não é um app comercial: é uma infraestrutura científica pública, criada no laboratório LISIS, perto de Paris, com mais de quinze anos de evolução. Ele serve a sociólogos, historiadores, bibliometristas… gente que estuda textos em grande escala — redes de coautoria, temas, territórios — mas que não é programadora. Por isso a plataforma roda no navegador, com formulários: o cálculo pesado fica no servidor, na França. E como o código é aberto, este TCC pôde auditar o script de importação linha a linha."
- **Conceito simples:** infraestrutura científica = "a estrada" sobre a qual a pesquisa anda; se a estrada tem buraco na entrada, toda a viagem sai torta.
- **Referência:** (CORTEXT, 2026); (ABDO, 2021).
- **Ligação:** Cap. 1, Contextualização; Cap. 2, §2.1.
- **Visual:** fundo `#F7F9FC`; 4 cartões-número (1.190 / 492 / 70 / 45 mil) em `#0B2C4A`; imagem gerativa pequena: *mapa-múndi pontilhado teal sobre marinho, sem texto*.
- **Cores/animação:** cartões `Fade` um a um (build); números em `#0B2C4A` 36 pt.
- **Erro comum:** IA inventar data de fundação ou nº de usuários diferentes — usar **só** os números acima, que são os do TCC.

### Slide 5 — Cap. 1 · O desafio: volume × heterogeneidade ★
- **Objetivo didático:** entender por que "importar" não é "arrastar um arquivo".
- **Texto na tela:**
  - **Volume:** dezenas de milhares de artigos, patentes, notícias, entrevistas
  - **Heterogeneidade:** cada fonte exporta de um jeito — WOS/ISI, Scopus (RIS), PubMed (XML), Factiva/LexisNexis (HTML), CSV, JSON, PDF…
  - Não existe "o" formato: existem dezenas de dialetos
- **Fala (≈75 s):** "Dois eixos explicam a dor. Primeiro, volume: um sociólogo baixa 40 mil artigos de uma vez. Segundo, heterogeneidade: cada base exporta num dialeto — a Web of Science usa um texto com marcadores, a Scopus usa RIS, a PubMed usa XML, jornal usa HTML… Não é como um sistema de banco, com uma tabela só. Cada arquivo é um pequeno idioma diferente, e alguém precisa traduzir todos para um formato único antes de qualquer análise."
- **Conceito simples:** heterogeneidade = cada fonte fala uma língua; *parsing* = tradução para uma língua só.
- **Referência:** (KITCHIN, 2014).
- **Ligação:** Cap. 1, Contextualização (2º parágrafo).
- **Visual:** dois painéis lado a lado (VOLUME: pilha de documentos; HETEROGENEIDADE: chips de formatos `CSV · RIS · XML · JSON · HTML · PDF · ZIP`). Chips em `#0B2C4A`/teal alternados.
- **Cores/animação:** painel da direita entra no 2º clique (`Fly-In` da direita); chips com `Fade` em cascata curta.
- **Erro comum:** listar 15 formatos em miudinho — máximo 7 chips visíveis; o resto vai para o backup B1.

### Slide 6 — Cap. 1 · *Data Parsing*: a porta de entrada (4 passos) ★
- **Objetivo didático:** gravar o fluxo upload → parsing → SQLite → análises e onde está o gargalo.
- **Texto na tela (fluxo horizontal 4 caixas):**
  - **1 Upload** do arquivo/ZIP → **2 *Data Parsing*** (traduz p/ padrão) → **3 Banco SQLite (.db)** → **4 Análises** (redes, tópicos, mapas…)
  - ⚠ Se a etapa 2 sai torta, **tudo depois** herda o erro
  - **66,4%** dos pedidos de ajuda do fórum nascem aqui (Cap. 2 prova)
- **Fala (≈75 s):** "Tudo passa por quatro passos. O pesquisador sobe o arquivo; o *Data Parsing* traduz esse dialeto para um banco SQLite único; só então as análises — redes, modelagem de tópicos, projeções — podem rodar. Reparem: a etapa 2 é a porta de entrada. Se ela trunca uma linha ou troca uma coluna, o erro não aparece aqui: aparece três capítulos depois, numa rede vazia. É esse efeito-cascata que o Capítulo 2 vai medir."
- **Conceito simples:** *parser* = tradutor estrutural; SQLite = a folha de cálculo-banco onde tudo vira tabela única.
- **Referência:** (CORTEXT, 2026); (SAMBASIVAN et al., 2021) — cascatas de dados.
- **Ligação:** Cap. 1, Contextualização (3º parágrafo); detalhado no Cap. 2, §2.1.
- **Visual:** fluxo em 4 formas (`Chevron`) `#0B2C4A`; etapa 2 com contorno `#B42318` + selo "GARGALO". Sem foto.
- **Cores/animação:** build esquerda→direita (1 clique/etapa); o número **66,4%** entra por último, em `#B42318` 40 pt.
- **Interação:** "Guardem o número 66,4% — ele volta no slide 16 com a prova."
- **Erro comum:** IA desenhar o fluxo vertical com ícones genéricos de nuvem — manter horizontal, padrão do TCC.

### Slide 7 — Cap. 1 · Os três conceitos em linguagem simples ★
- **Objetivo didático:** a plateia carrega 3 definições que sustentam a aula inteira.
- **Texto na tela (3 cartões):**
  - **Observabilidade Sociotécnica** — tornar visível ao pesquisador *o que o sistema fez* com os dados dele, sem expor o código
  - ***Data Profiling*** — exame preventivo do arquivo *antes* do envio (codificação, delimitadores, chaves, datas)
  - **RAG** — o modelo de IA só responde usando trechos reais da documentação e do histórico de suporte
- **Fala (≈90 s):** "Três conceitos sustentam tudo. Primeiro, observabilidade sociotécnica: na engenharia, é enxergar o estado interno de um sistema pelas suas saídas — logs, rastros. Aqui, transponho isso para pesquisadores sociais: ver as regras que mexeram nos seus dados, em linguagem humana. Segundo, *Data Profiling*: um exame de sangue do arquivo antes de ele entrar no banco. Terceiro, RAG: em vez de deixar a IA 'palpitar', ela só pode responder a partir de documentos verificados — o manual e doze anos de fórum resolvido. Profiling evita o erro antes; RAG explica o erro depois."
- **Conceito simples:** Profiler = conferência de bagagem no check-in; RAG = atendente que só fala consultando o manual (nada de resposta inventada).
- **Referência:** (MAJORS, 2022) observabilidade; (WANG, 1996; NAUMANN, 2014; ABEDJAN, 2015) profiling; (LEWIS, 2020; GAO, 2023) RAG.
- **Ligação:** Cap. 1, Conceitos Fundamentais; aprofundado no Cap. 3.
- **Visual:** 3 cartões verticais `#F7F9FC` com borda teal; ícones simples (olho / lupa-checklist / livro+seta) desenhados em formas, sem emoji.
- **Cores/animação:** build 1 cartão/clique; palavras-chave em negrito `#0B2C4A`.
- **Erro comum:** IA expandir definições em parágrafos — aqui **só** a frase de cada cartão entra na tela; o resto é fala.

### Slide 8 — Cap. 1 · Pergunta de pesquisa e objetivo geral ★
- **Objetivo didático:** a plateia ouve a pergunta central uma única vez, inteira.
- **Texto na tela (pergunta grande, destacada):**
  - *Como a combinação de **Profiling preventivo** (determinístico) + **RAG local** pode reduzir a opacidade das falhas de importação no CorText Manager e dar autonomia diagnóstica a pesquisadores sociais?*
  - **Objetivo geral:** conceituar, desenvolver, documentar e avaliar esse assistente, traduzindo logs em diagnósticos compreensíveis
- **Fala (≈60 s):** "Esta é a pergunta que o TCC inteiro responde. Notem as duas palavrinhas de método: 'determinístico' e 'local'. Determinístico, porque contar delimitadores e validar codificação é conta exata — não se pede a um modelo de linguagem para contar vírgulas. Local, porque os dados são sensíveis e o modelo roda na máquina do pesquisador, via Ollama, sem nuvem comercial."
- **Conceito simples:** pergunta de pesquisa = a pergunta que, se respondida, termina o trabalho (o resto é o caminho).
- **Referência:** pergunta retomada e desdobrada no fim do Cap. 3.
- **Ligação:** Cap. 1, Problema de Pesquisa e Objetivos.
- **Visual:** fundo `#0B2C4A`, pergunta em branco 28–32 pt ocupando o miolo; objetivo geral em faixa `#0E7C7B` na base.
- **Cores/animação:** pergunta já entra inteira (Fade); faixa do objetivo no 2º clique.
- **Erro comum:** IA resumir a pergunta com suas palavras — **transcrever exatamente** como acima (versão condensada fiel do TCC).

### Slide 9 — Cap. 1 · Cinco objetivos específicos (o mapa das evidências)
- **Objetivo didático:** cada objetivo vira uma parada mensurável da aula.
- **Texto na tela (a→e com seta ao capítulo):**
  - **a)** Caracterizar o problema (fórum + código) → Cap. 2 ✅
  - **b)** Extrair/vetorizar fórum + manual (base do RAG) → Caps. 4–5 🔄
  - **c)** Construir o *Profiler* Python (CSV/RIS/JSON/XML/HTML/ZIP + SQLite) → Cap. 5 ⏳
  - **d)** Log Explainer/RAG via Ollama traduzindo logs → Cap. 5 ⏳
  - **e)** Homologar: Injeção de Falhas + Teste A/B → Caps. 5–6 ⧗
- **Fala (≈75 s):** "Cada objetivo específico tem endereço no trabalho e um estado. O (a) já está provado no Capítulo 2 — é a auditoria do fórum. O (b) avança: já extraímos os 298 tópicos; falta vetorizar tudo. Os (c) e (d) são o sistema: o Profiler determinístico e o explicador de logs. E o (e) é a prova final, com dois experimentos que vou detalhar. Quando eu disser 'capítulo tal', é este mapa que estou seguindo."
- **Conceito simples:** objetivo ≠ intenção vaga: é meta com verbo + entrega + onde se verifica.
- **Referência:** — (estrutura do próprio TCC).
- **Ligação:** Cap. 1, Objetivos Específicos; estados conforme cronograma Cap. 4 (§4.5/Tabela 7).
- **Visual:** lista vertical com chips de estado (✓/🔄/⏳/⧗) coloridos; sem imagem gerativa.
- **Cores/animação:** build 1 linha/clique; chips: a teal, b âmbar, c/d cinza, e vermelho contornado (pendente ≠ erro, é "a medir").
- **Erro comum:** IA esconder os estados e parecer tudo concluído — **os selos são obrigatórios** (fidelidade).

### Slide 10 — Cap. 1 · Motivação e relevância (técnica + científica)
- **Objetivo didático:** fechar o Cap. 1 com "por que isso importa" em dois planos.
- **Texto na tela (2 colunas):**
  - **Técnico/SI:** qualidade de dados + IA local resolvendo problema real de infraestrutura científica; IA sai do resumo de texto e vai para depuração assistida
  - **Científico:** silêncio na entrada apaga atores e distorce redes sem ninguém perceber; autonomia do pesquisador + alívio da equipe do LISIS
- **Fala (≈75 s):** "A motivação tem dois andares. No técnico, é um belo problema de Sistemas de Informação: pegar modelos de linguagem abertos e locais — sem custo por token, sem vazar dado sigiloso — e usar para depuração, não para gerar texto bonito. No científico, é mais grave: se a importação apaga silenciosamente uma linha ou zera uma coluna de endereços, a rede social que o pesquisador vai publicar já nasce mutilada — e ele nunca vai saber. Proteger essa porta de entrada é proteger a ciência que sai do outro lado."
- **Conceito simples:** relevância = quem ganha, o quê, se isto der certo (não "o tema é interessante").
- **Referência:** (MAJORS, 2022; LEWIS, 2020); (LATOUR, 1987; BOWKER, 1999; D'IGNIZIO & KLEIN, 2020).
- **Ligação:** Cap. 1, Motivação e Relevância.
- **Visual:** 2 painéis; esquerda ícone engrenagem+escudo, direita ícone rede/in inscrições — formas simples, fundo `#F7F9FC`.
- **Cores/animação:** build por painel; títulos dos painéis em `#0B2C4A`, palavras de impacto em teal.
- **Erro comum:** IA gerar parágrafo único corrido — manter 2 colunas espelhadas.

---

## 5. Slides principais — Capítulos 2 e 3: problema e teoria

### Slide 11 — DIVISOR · Capítulo 2: A Plataforma e o Problema (hoje)
- **Objetivo didático:** respiro + anúncio: "agora a prova".
- **Texto na tela:** Capítulo 2 — *A Plataforma CorText Manager e a Caracterização do Problema* · subtítulo: "Como é hoje, onde falha, e quantos chamam por socorro"
- **Fala (≈20 s):** "Capítulo 2: saímos da motivação para a evidência. Como funciona hoje, como falha, e quanta gente trava."
- **Visual:** fundo `#0B2C4A` chapado, número "2" gigante `#0E7C7B` 120 pt à esquerda, título branco. Transição `Fade` de entrada e saída; sem animação interna.
- **Erro comum:** IA reutilizar layout de conteúdo — divisor é **só** divisor.

### Slide 12 — Cap. 2 · O fluxo hoje e a dependência do SQLite
- **Objetivo didático:** saber onde o erro nasce e por que ele se propaga.
- **Texto na tela:**
  - Arquivos/CSVs/ZIPs sobem → *parser* (`parser_science_se.py`) traduz → **SQLite único (.db)** → análises
  - O .db guarda: variáveis literais + normalizadas + derivadas
  - Rastreabilidade grafo↔documento depende **100%** dessa fidelidade
- **Fala (≈75 s):** "Detalhemos o hoje. O pesquisador sobe arquivos ou um ZIP, escolhe o dialeto no formulário, e o script `parser_science_se.py` gera um único banco SQLite com três camadas: o que veio literal do documento, o que foi normalizado e o que será calculado depois. É a partir desse .db que tudo roda — redes, tópicos, mapas. A virtude é a rastreabilidade: dá para voltar do grafo macro ao texto individual. O preço: se a tradução inicial falha, falha a cadeia inteira — só que o sintoma aparece lá na frente."
- **Conceito simples:** inscrição concreta (Abdo) = o documento amarrado ao número; sem a amarra, o grafo vira enfeite.
- **Referência:** (ABDO, 2021); (CORTEXT, 2026).
- **Ligação:** Cap. 2, §2.1 (Arquitetura Geral); Cap. 3 retoma via Abdo.
- **Visual:** fluxo horizontal 4 chevrons; baixo, 3 caixinhas empilhadas rotuladas "literais / normalizadas / derivadas" → "um .db só".
- **Cores/animação:** build fluxo (1/clique) e depois as 3 camadas; `.db` em destaque teal.
- **Erro comum:** IA mostrar código Python do parser — nada de código neste slide (código só no Slide 30, em 1–2 linhas).

### Slide 13 — Cap. 2 · Cinco famílias de formatos suportados
- **Objetivo didático:** dimensão real da heterogeneidade (não decorar formato por formato).
- **Texto na tela (5 cartões):**
  - **Bibliométricos:** WOS/ISI · RIS (Scopus/EBSCO) · PubMed XML
  - **Imprensa/web:** Factiva · LexisNexis · Europresse · Guardian (API)
  - **Tabulares/gerais:** CSV · XLS · JSON · patentes · SMS
  - **Texto denso:** TXT · DOCX · PDF (convertidos no servidor)
  - **Delegados a Docker:** ISTEX · NBIB
- **Fala (≈60 s):** "São cinco famílias, mais de vinte dialetos. Cada uma com extrator próprio — e os delegados a contêiner Docker, como ISTEX, com vida própria fora do script principal. Guardem: quando o assistente promete cobrir 'CSV, RIS, JSON, XML, HTML e ZIP', ele está prometendo cobrir a zona onde o fórum mais grita — o slide 35 mostra o ranking."
- **Conceito simples:** família de formatos = grupo de "línguas aparentadas" que compartilham extrator.
- **Referência:** (CORTEXT, 2026); taxonomia completa no Apêndice A.
- **Ligação:** Cap. 2, §2.1 (Fontes e Famílias); Apêndice A.
- **Visual:** 5 cartões em leque/grid 3+2, fundo `#F7F9FC`; nenhum ícone de software real (marcas só como texto).
- **Cores/animação:** `Fade` em cascata 1→5; cartão Docker com selo "⚠ fora do script principal" em âmbar.
- **Erro comum:** IA de slides inventar formatos novos (ex.: Parquet) — **só** os listados.

### Slide 14 — Cap. 2 · Dois modos de falha (o coração do problema) ★
- **Objetivo didático:** a plateia distingue degradação silenciosa de interrupção opaca.
- **Texto na tela (tabela 2 linhas):**
  | Falha silenciosa ✕ | Interrupção opaca ✕ |
  |---|---|
  | `try/except` engole o erro; trunca coluna; apaga linha não-UTF-8 | ZIP com acento trava; PDF estoura 200 s; Docker ISTEX sem memória |
  | Entrega .db "válido", porém mutilado | Interface mostra só **"No info in Logs"** |
  | Sintoma tardio: rede vazia | Sem rastro: pesquisador não sabe o que violou |
- **Fala (≈90 s):** "O código legado tem dois comportamentos. Na degradação silenciosa, ele fatiou a coluna excedente, apagou a linha com problema de codificação, preencheu célula vazia — e entregou um banco bonitinho, mutilado. Na interrupção opaca, ele trava ou morre — timeout de PDF, arquivo ZIP com acento, falta de memória no Docker — e a interface, para não assustar não-programadores, suprime o traceback e mostra 'No info in Logs'. Entre o silêncio que mente e o erro que não explica, o pesquisador fica sem diagnóstico. É exatamente nesse buraco que o assistente entra."
- **Conceito simples:** erro silencioso = exame com resultado trocado sem alerta; erro opaco = exame devolvido com carimbo "não sei dizer".
- **Referência:** (SAMBASIVAN et al., 2021) cascatas; (CORTEXT, 2026).
- **Ligação:** Cap. 2, §2.1 (Comportamento Atual de Falhas); as 22 anomalias estão no Apêndice A → Slide 30.
- **Visual:** tabela 2 colunas fundo `#F7F9FC`; coluna esquerda borda vermelha, direita borda âmbar; frase "No info in Logs" em chip monoespacado `#B42318`.
- **Cores/animação:** coluna esquerda no 1º clique, direita no 2º; nada piscando.
- **Interação:** "Qual é pior para uma ciência empírica: o sistema que trava, ou o que finge que deu certo?" (pausa de 5 s, sem esperar resposta longa).
- **Erro comum:** IA suavizar como "dois tipos de erro" genérico — manter os exemplos concretos (UTF-8, 200 s, Docker).

### Slide 15 — Cap. 2 · Auditoria do fórum: método censitário (não é amostra)
- **Objetivo didático:** confiar no número 66,4% porque o método foi total e auditável.
- **Texto na tela:**
  - Fórum oficial raspado **integralmente**: 34 páginas · **298 tópicos únicos** · 2014–2026
  - Extrator `extract_forum.py`: assíncrono, JSON-LD, retries → `forum_topics.csv/.json` + `forum_corpus.md`
  - Dois atores assimétricos: **usuários** (sociais/política/comunicação, sem treino em dados) × **Staff LISIS** (engenheiros que respondem e consertam)
- **Fala (≈75 s):** "Para não ficar no 'achismo', fiz uma auditoria censitária — sem amostra, sem recorte: as 34 páginas inteiras do fórum, 298 tópicos únicos de 2014 a outubro de 2026. O script `extract_forum.py` coleta em paralelo, com novas tentativas, e salva o mesmo acervo em três formatos que conferem entre si. E o perfil que emerge é assimétrico: de um lado, pesquisadores de ciências sociais com altíssimo repertório no tema deles, mas sem formação em SQL ou codificação; do outro, o Staff do LISIS. Essa assimetria é sociológica, não é falha de ninguém — é o desenho que o próximo slide quantifica."
- **Conceito simples:** censo ≠ amostra: aqui não se entrevistou 30 pessoas; contou-se **tudo** que foi publicado.
- **Referência:** (CORTEXT, 2026); (CRAWL4AI, 2026).
- **Ligação:** Cap. 2, §2.2; método detalhado Cap. 4, Etapa 2 (Tabelas 5–6); dicionário no Apêndice B.
- **Visual:** 3 cartões-número (34 / 298 / 12 anos); abaixo, 2 silhuetas/ícones contrastados "Pesquisador" × "Staff LISIS" (formas, sem foto de pessoas).
- **Cores/animação:** números `Fade` juntos; perfis lado a lado no 2º clique.
- **Erro comum:** IA chamar de "pesquisa com 298 participantes" — são **tópicos**, não pessoas.

### Slide 16 — Cap. 2 · Resultado: 66,4% nasce na importação ★
- **Objetivo didático:** o número-âncora da aula, lido do gráfico real.
- **Texto na tela:**
  - **66,4% (198/298)** dos chamados nasceram no *Data Parsing*
  - Direto 84 (28,2%) + **Derivado 114 (38,3%)** — o erro só aparece depois
  - Exemplo: Tópico #203 — 500 registros WOS "OK", tabela `address` vazia
- **Fala (≈75 s):** "Eis o resultado. A categoria oficial *Data processing* tem 84 tópicos, 28,2%. Mas lendo os 298 integralmente, aparecem outros 114 cujo erro eclodiu já em redes ou tópicos — a rede vazia do Tópico #2, por exemplo — e cuja causa raiz a equipe provou estar na importação. Somando: 198 de 298, 66,4%. É transferência de erro no tempo: o parser cala na entrada, a análise grita na saída. SambaSivan chama isso de cascata de dados."
- **Conceito simples:** Parsing Derivado = dor de cabeça diagnosticada no pronto-socorro, mas causada pelo que se comeu de manhã.
- **Referência:** (SAMBASIVAN et al., 2021); dados (CORTEXT, 2026). Tabela 1 do Cap. 2.
- **Ligação:** Cap. 2, §2.2 (Distribuição Quantitativa); critérios heurísticos na Tabela 6 do Cap. 4.
- **Visual:** **figura real** `images/figura1_decomposicao.png` ocupando ≥ 60% do slide; número **66,4%** em 54 pt `#B42318` à direita, texto enxuto.
- **Cores/animação:** gráfico `Fade` único; número entra no 2º clique (build). Nada mais se move.
- **Erro comum:** IA redesenhar o gráfico com outros valores — **usar o PNG do repositório**, só renumerar "Figura 1" na legenda da aula.

### Slide 17 — Cap. 2 · *Staff as Human Parser*: 81% e 12 anos de persistência ★
- **Objetivo didático:** humanizar o gargalo e nomear o fenômeno cunhado no TCC.
- **Texto na tela:**
  - **81,0%** dos chamados de *Data processing* (68/84) exigiram mão direta do Staff
  - Tese do TCC: o especialista vira **"parser humano"** — trabalho invisível de articulação
  - Problema **estrutural e persistente** (2014–2026), não bug de uma versão; 9 dos 10 tópicos mais vistos são de parsing
- **Fala (≈90 s):** "Dez mãos: em 81% dos chamados de importação, um engenheiro do LISIS precisou abrir o projeto do usuário, fuçar a planilha e traduzir o traceback na mão. Cunho o nome *Staff as Human Parser*: quando a camada automática de diagnóstico não existe, o humano especialista a substitui — repetidamente, por doze anos, enquanto formatos externos mudam e usuários novos chegam. Star, Bowker, D'Ignizio chamam isso de trabalho invisível e de articulação. O assistente não vem 'substituir o Staff': vem fazer a parte repetível desse trabalho, na máquina do pesquisador, e devolver ao Staff o que é de engenharia de verdade."
- **Conceito simples:** *Staff as Human Parser* = o técnico é obrigado a ser o "tradutor" que o software não é.
- **Referência:** (STAR, 1999; BOWKER, 1999; EDWARDS, 2010; D'IGNIZIO & KLEIN, 2020).
- **Ligação:** Cap. 2, §2.2 (Dependência Operacional + Tabela 2 top-10 visualizações: #280, #269, #267…).
- **Visual:** metade esquerda **figura real** `images/figura6_persistencia.png`; direita, número 81,0% + definição em 1 frase. (Backup B3 traz a Tabela 2 completa se perguntarem.)
- **Cores/animação:** figura `Fade`; 81% no 2º clique; sem outras animações.
- **Erro comum:** IA apresentar como crítica à equipe do LISIS — tom é de reconhecimento: o Staff é a *ground truth* do sistema (Slide 22/32).

### Slide 18 — DIVISOR · Capítulo 3: Fundamentação Teórica
- **Objetivo didático:** anunciar a virada "do problema para os conceitos".
- **Texto na tela:** Capítulo 3 — *Fundamentação Teórica e Trabalhos Relacionados* · subtítulo: "Três lentes: dados, IA e sociedade — e a lacuna entre elas"
- **Fala (≈20 s):** "Capítulo 3: por que as soluções são estas três — qualidade de dados, RAG local e STS — e não outras."
- **Visual:** igual ao Slide 11 (fundo `#0B2C4A`, "3" teal gigante). `Fade` entrada/saída.

### Slide 19 — Cap. 3 · Qualidade de dados não é "sem erro": é adequação ao uso ★
- **Objetivo didático:** a definição clássica que o Profiler operacionaliza.
- **Texto na tela:**
  - **Wang (1996):** qualidade = *fitness for use* — boa *para quem vai usar*
  - 4 dimensões: **intrínseca** (precisão) · **contextual** (completude) · **representacional** (formato legível) · **acessibilidade**
  - ***Profiling* (Naumann/Abedjan):** medir estrutura *antes* da carga — esquema, codificação, delimitadores, nulos, duplicadas
- **Fala (≈90 s):** "Wang e colegas, em 1996, tiraram a qualidade de dados do 'sem erro de sintaxe' e colocaram no 'adequada ao uso de quem consome'. Um arquivo pode ser sintaticamente perfeito e inútil — ou o contrário. Daí as quatro dimensões. *Profiling* é o instrumento: rotinas determinísticas que extraem metadados rigorosos — quantos delimitadores por linha, qual a codificação real dos bytes, há chaves duplicadas? Sem IA generativa aqui: é contagem exata. Esta é a leitura teórica do módulo preventivo do Capítulo 5."
- **Conceito simples:** *fitness for use* = remédio certo para o paciente certo; "sem erro" é só o rótulo.
- **Referência:** (WANG et al., 1996; RAHM & DO, 2000; BATINI et al., 2016; NAUMANN, 2014; ABEDJAN et al., 2015).
- **Ligação:** Cap. 3, §3.1; dimensões usadas na matriz de requisitos (Tabela 8, Cap. 5).
- **Visual:** 4 chips horizontais (INTRÍNSECA/CONTEXTUAL/REPRESENTACIONAL/ACESSIBILIDADE) + faixa inferior "Profiling = medir antes de carregar".
- **Cores/animação:** chips `Fade` sequencial (build); faixa teal no último clique.
- **Erro comum:** IA reduzir a "precisão e completude" só — as quatro dimensões são o mapa dos requisitos.

### Slide 20 — Cap. 3 · A tensão: ser tolerante ou ser rigoroso? (GIGO × Lei de Postel)
- **Objetivo didático:** justificar por que o assistente audita *sem* mudar o servidor.
- **Texto na tela:**
  - **Schema-on-Write** (rígido, SQLite) × postura liberal "aceita e segue" (Lei de Postel)
  - O CorText escolheu proteger o servidor compartilhado → tolerância silenciosa
  - Preço empírico: **38,3%** estoura tarde (Parsing Derivado, Slide 16)
  - Exemplos reais: `yield('')` apaga linha · `row[:nb_field]` trunca · `"NA"→"0"` cria nó fantasma
- **Fala (≈90 s):** "Há uma tensão clássica. Bancos relacionais validamschema na escrita; sistemas flexíveis leem tolerantes. O CorText, servindo centenas de instituições num servidor só, escolheu a tolerância defensiva — compreensível. O problema é o custo: como Kleppmann mostraria, tolerar silenciosamente transforma lixo em viés. Vejam três linhas reais do parser: descartar a linha inteira quando o byte não é UTF-8; cortar colunas excedentes com uma vírgula não escapada; e converter o texto 'NA' — dado ausente — no número '0', criando um ator fantasma na rede. O Profiler não propõe endurecer o servidor: ele audita no cliente, com educação, antes do estrago."
- **Conceito simples:** Lei de Postel = "seja liberal no que aceita"; aqui, liberal demais virou mordaça diagnóstica.
- **Referência:** (KLEPPMANN, 2017); exemplos §3.1 e Apêndice A (Anomalias 1, 3, 18).
- **Ligação:** Cap. 3, §3.1 (tensão Schema-on-Write × Schema-on-Read).
- **Visual:** balança/painel "RIGOR × TOLERÂNCIA" com as 3 linhas de código em caixas monoespacadas curtas (máx. 1 linha cada, fonte Courier 20 pt).
- **Cores/animação:** exemplos entram 1/clique à direita; nenhuma animação nas caixas de código além do Fade inicial.
- **Erro comum:** IA cola blocos longos de Python — mostrar **só** os 3 fragmentos nomeados, um por linha.

### Slide 21 — Cap. 3 · Por que RAG? LLM "solto" alucina menu que não existe ★
- **Objetivo didático:** entender alucinação como risco operacional, não curiosidade.
- **Texto na tela:**
  - **LLM genérico (*vanilla*):** "papagaio estocástico" (Bender) — texto plausível, fato inventado (Ji)
  - Sem conhecer o CorText, sugere parâmetro/botão **que não existe**
  - **RAG (Lewis; Gao):** busca trechos verificados → LLM só sintetiza **a partir deles**
  - Duas etapas: indexar (fórum+manual → vetores) → gerar ancorado na recuperação
- **Fala (≈90 s):** "Por que não perguntar o erro direto a um modelo genérico? Porque modelos de linguagem, como mostram Bender e Ji, produzem texto fluente com base em probabilidade — as famosas alucinações. Perguntado sobre um traceback do CorText, o modelo vanilla pode inventar um menu ou um parâmetro que não existe, com a maior confiança. O RAG, de Lewis e colaboradores, amarra: primeiro recupera, num índice vetorial, os trechos do manual e das resoluções reais do Staff; depois o modelo só pode sintetizar a partir daí. É a diferença entre um palpite elegante e uma resposta com fonte."
- **Conceito simples:** RAG = prova com consulta permitida; vanilla = prova de memória sem ter estudado a matéria.
- **Referência:** (BENDER et al., 2021); (JI et al., 2023); (LEWIS et al., 2020); (GAO et al., 2023).
- **Ligação:** Cap. 3, §3.2; avaliação dessa diferença é o Teste A/B (Slide 34, H2).
- **Visual:** diagrama 2 etapas (📚 manual+fórum → vectores → 🔎 recuperação → 🤖 síntese ancorada) em formas (`Process`), vanilla riscado à esquerda com selo "risco: inventa interface".
- **Cores/animação:** etapa a etapa por clique (4 cliques); selo vanilla em `#B42318`.
- **Erro comum:** IA desenhar cérebro/cérebro robô genérico — manter o **fluxo documental** como desenho principal.

### Slide 22 — Cap. 3 · IA local (Ollama) e onde regra determinística basta
- **Objetivo didático:** defender as duas escolhas arquiteturais controversas: local, e nem tudo com IA.
- **Texto na tela:**
  - **Local/open-weights (Ollama):** Llama 3 · Mistral · Phi-3 — sigilo de *corpora*, custo zero de token
  - **Regra basta** (contar delimitador, validar UTF-8) → Python/Pandas, sem LLM
  - **RAG é necessário** quando: causa depende do contexto (formato+log+histórico), muda toda hora, e precisa ser explicada a não-programadores
- **Fala (≈75 s):** "Duas defesas. Primeira, privacidade: entrevistas qualitativas sob sigilo, patentes, documentos restritos — nada disso pode ir para uma API comercial. Modelos abertos compactos rodam na máquina do pesquisador via Ollama. Segunda, parcimônia: para contagem exata, usar rede neural seria desperdício e fonte de erro numérico. Regras onde são suficientes; RAG onde a combinatória explode — o mesmo erro de SQLite muda de causa conforme o formato, e as resoluções novas entram só reindexando, sem reprogramar if/else."
- **Conceito simples:** soberania computacional = suas chaves, sua fechadura; regra × IA = martelo para prego, serra para madeira (não o contrário).
- **Referência:** Cap. 3, §3.2 (contraponto regra × geração); RNF01/RNF03 (Cap. 5).
- **Ligação:** Cap. 3, §3.2; decisão vira requisitos RNF01 e RNF03 (Slide 31).
- **Visual:** tabela 2 linhas (Determinístico | RAG) × 3 critérios; selo "Ollama · local" em teal.
- **Cores/animação:** linha "regra basta" 1º clique; linha "RAG necessário" no 2º. Sem imagem gerativa neste slide.
- **Erro comum:** IA apresentar Ollama como "API de nuvem" — grifar **local, na máquina do usuário**.

### Slide 23 — Cap. 3 · Observabilidade Sociotécnica: abrir a caixa-preta seletivamente ★
- **Objetivo didático:** o conceito-título do TCC, em 3 movimentos teóricos.
- **Texto na tela:**
  - **Majors:** observabilidade = reconstruir o interno pelas saídas (logs/traces/métricas) — inclusive falhas inéditas
  - **Latour:** caixa-preta estabilizada esconde mediações · **Bowker:** infraestrutura só aparece **na quebra**
  - **STS:** dado "bruto" não existe (Gitelman/Kitchin); fricção (Edwards) quebra a inscrição (Abdo)
  - **Proposta:** abrir a caixa **só no risco/breakdown**, em linguagem pedagógica
- **Fala (≈90 s):** "Este é o conceito que dá nome ao trabalho. Majors, na engenharia, separa observabilidade de monitoramento: não é só checar limite conhecido, é poder investigar o desconhecido a partir dos rastros. Latour ensina que estabilizar um artefato fecha sua caixa-preta — usuário vê entrada e saída, não o miolo. Bowker completa: a infraestrutura classificatória fica invisível até quebrar. E Gitelman lembra: dado bruto é um oximoro — todo arquivo já vem moldado pela fonte. A minha proposta sociotécnica é fina: não escancarar a caixa — o que Parnas e Norman são corretos em proteger — mas abri-la seletivamente, traduzida, no momento preventivo ou na quebra. É isso que chamam mediação pedagógica."
- **Conceito simples:** caixa-preta saudável = micro-ondas com timer: você não precisa da fiação; precisa que ele avise quando a comida não esquentou — e por quê.
- **Referência:** (MAJORS, 2022); (LATOUR, 1987); (BOWKER & STAR, 1999); (PARNAS, 1972; NORMAN, 2013); (GITELMAN, 2013; KITCHIN, 2014; EDWARDS, 2010; ABDO, 2021).
- **Ligação:** Cap. 3, §3.3 (inteiro); fundamenta o conceito *Staff as Human Parser* (Slide 17).
- **Visual:** esquema 3 caixas com setas: `logs/traces → reconstrução → diagnóstico humano`; caixa-preta fechada à esquerda, "aberta seletivamente" à direita (portinhola teal).
- **Cores/animação:** build conceito/clique; portinhola acende em teal no último clique.
- **Erro comum:** IA resumir STS como "sociologia sobre tecnologia" genérica — os quatro autores nomeados são obrigatórios na tela/fala.

### Slide 24 — Cap. 3 · Trabalhos relacionados, lacuna e pergunta desdobrada (H1/H2)
- **Objetivo didático:** posicionar o TCC e preparar o método.
- **Texto na tela:**
  - **Pandera/Great Expectations/OpenRefine:** bons, mas exigem programar e desconhecem as 22 regras do CorText
  - **RAG de logs em nuvem:** só reativo (após quebra visível), não pega perda silenciosa, vaza sigilo
  - **IA em humanidades:** foca conteúdo (tópicos/entidades), não a porta de entrada
  - **Lacuna:** ninguém une Profiling específico + RAG local preventivo+reativo → pergunta vira **3 dimensões → H1 (prevenir), H2 (explicar)**
- **Fala (≈90 s):** "Comparando com o que existe: validadores como Pandera são excelentes para engenheiros de dados, mas exigem escrever contratos em Python e não conhecem as idiossincrasias do CorText — o separador `|%|`, o limite de 4 KB do Sniffer, o gatilho `nombre_de_personnes_`. Soluções RAG de logs são reativas e em nuvem. E a IA em humanidades digitais olha para o conteúdo, não para a infraestrutura. A lacuna é exatamente a interseção. Dela, a pergunta de pesquisa se desdobra em preventivo, cognitivo e sociotécnico — que viram, no Capítulo 4, as hipóteses H1 e H2."
- **Conceito simples:** lacuna = cadeira vazia entre três mesas ocupadas; o trabalho senta nela.
- **Referência:** (BANTILAN, 2020) Pandera; (NAUMANN, 2014; ABEDJAN, 2015); (LEWIS, 2020; GAO, 2023; MAJORS, 2022); (ABDO, 2021; D'IGNIZIO & KLEIN, 2020; SAMBASIVAN et al., 2021). Tabelas 3–4 do Cap. 3.
- **Ligação:** Cap. 3, §3.4 (Tabelas 3 e 4 — versão resumida aqui; tabelas completas no backup B4).
- **Visual:** 3 linhas comparativas com ✕ teal/vermelho + linha final destacada "não existe: Profiling específico + RAG local".
- **Cores/animação:** build linha/clique; lacuna em faixa `#0B2C4A`/texto branco no final.
- **Erro comum:** IA afirmar que Pandera "não presta" — tom é de complementaridade (público diferente).

---

## 6. Slides principais — Capítulos 4 e 5: método e sistema

### Slide 25 — DIVISOR · Capítulo 4: Metodologia
- **Objetivo didático:** anunciar hipóteses testáveis (não "metodologia" abstrata).
- **Texto na tela:** Capítulo 4 — *Metodologia* · subtítulo: "Premissas, hipóteses H1/H2, seis etapas e escopo fechado"
- **Fala (≈15 s):** "Capítulo 4: como transformei a pergunta em testes — com meta quantitativa."
- **Visual:** fundo `#0B2C4A`, "4" teal gigante. `Fade` entrada/saída.

### Slide 26 — Cap. 4 · Premissas, H1/H2 e o que fica FORA do escopo ★
- **Objetivo didático:** banca memoriza as duas hipóteses com limiar.
- **Texto na tela:**
  - **H1 (Perfil preventivo):** Profiling detecta linha/coluna/anomalia em **≥ 80%** dos arquivos ruins controlados, *antes* da perda
  - **H2 (RAG local):** com RAG > mesmo modelo *vanilla* em causa raiz, sem alucinar interface, com instrução acionável
  - **Fora:** interpreta conteúdo sociológico? Não. Mexe no servidor? Não. Opina em rede/tópico? Não.
  - Premissas: problema é real (66,4%) · fórum+manual bastam como memória · falhas locais espelham produção
- **Fala (≈90 s):** "Metodologia aqui significa hipótese com número. H1: o Profiler precisa acertar pelo menos 80% da bateria de arquivos propositalmente corrompidos — cada acerto é uma perda silenciosa evitada. H2: o mesmo modelo, com e sem RAG, julgado contra a resposta real do Staff — causa raiz certa, zero invenção de menu, orientação utilizável por um sociólogo. E o escopo é deliberadamente pequeno: só a porta de entrada, só metadados e logs, sem tocar no servidor — assim a avaliação fica limpa."
- **Conceito simples:** hipótese = promessa mensurável ("se eu estiver errado, o número mostra").
- **Referência:** (HSUEH et al., 1997) injeção de falhas — método da H1.
- **Ligação:** Cap. 4, §4.1 (Premissas, H1/H2, Delimitação a–c).
- **Visual:** 2 cartões H1/H2 grandes; faixa inferior "FORA do escopo" com 3 proibições riscadas.
- **Cores/animação:** H1 clique 1, H2 clique 2, faixa proibida clique 3. Limiar **80%** em teal 36 pt.
- **Erro comum:** IA apresentar H1/H2 como já comprovadas — **são hipóteses a testar** (resultados ⧗, Slide 37).

### Slide 27 — Cap. 4 · Classificação da pesquisa e as seis etapas ★
- **Objetivo didático:** ver o percurso inteiro em uma imagem.
- **Texto na tela:**
  - Pesquisa **aplicada, quali-quantitativa**: censo estatístico + leitura STS do código + experimento de engenharia
  - Etapas: **1** teoria+código legado → **2** extração/auditoria fórum ✅ → **3** vetorização 🔄 → **4** Profiler ⏳ → **5** RAG/Ollama ⏳ → **6** homologação+UFBA 🔄
  - Testes não paramétricos: Kruskal-Wallis / Mann-Whitney (Cap. 6)
- **Fala (≈75 s):** "O desenho é misto de propósito. Quantitativo, no censo dos 298 tópicos e nos testes estatísticos do Capítulo 6. Qualitativo, na dissecação do código legado à luz de STS. E experimental, na implementação e nos testes controlados — independentes do servidor da França, portanto reproduzíveis. As seis etapas estão neste fluxo: teoria e código, extração, base vetorial, Profiler, RAG, e homologação com avaliação na UFBA."
- **Conceito simples:** método misto = termômetro (número) + conversa (sentido) + experimento (causa).
- **Referência:** (KRUSKAL & WALLIS, 1952); (MANN & WHITNEY, 1947) — testes do Cap. 6.
- **Ligação:** Cap. 4, §§4.2–4.3.
- **Visual:** **figura real** `images/fluxo_metodologico.png` em tela cheia com título; selos de estado sobrepostos apenas se a figura já não os trouxer (não redesenhar). 🖼 Conferir acentos da Etapa 6 antes (nota de elaboração).
- **Cores/animação:** figura `Fade` único; ao clicar, destacar Etapa 2 em teal 2 s (zoom 105% na região, sem recortar a imagem).
- **Erro comum:** IA recriar o fluxograma com texto diferente — usar o PNG; se gerar versão nova, transcrever os rótulos desta tela.

### Slide 28 — Cap. 4 · Ferramentas: stack aberto, local e reproduzível
- **Objetivo didático:** banca técnica vê coerência ferramenta↔requisito.
- **Texto na tela (4 camadas):**
  - **Dados:** Python 3.10+ · Pandas · `sqlite3` · `re` · `zipfile` · `chardet/codecs`
  - **Extração/estatística:** `aiohttp` + Crawl4AI · JSON-LD · `scipy/numpy/matplotlib/seaborn`
  - **IA local:** Ollama (Llama 3 8B · Mistral 7B · Phi-3 Mini) · ChromaDB (embeddings, similaridade de cosseno)
  - **Interface:** Streamlit (drag-and-drop) · GitHub/GitLab aberto
- **Fala (≈60 s):** "A escolha foi guiada por quatro filtros: aberto, reprodutível, local e sem custo de licença ou de token. Python casa com o ecossistema CorText; Pandas e afins fazem a parte determinística; Ollama e ChromaDB, a parte de IA, tudo local; Streamlit dá a tela companion sem exigir login nem servidor. Nada aqui é caixa-preta comercial — um colega pode rerodar o pipeline inteiro."
- **Conceito simples:** stack = pilha de ferramentas; cada camada tem um porquê (não é gosto pessoal).
- **Referência:** (CRAWL4AI, 2026); repositórios (CORTEXT GITLAB, 2026).
- **Ligação:** Cap. 4, §4.4 (Ferramentas e Tecnologias a–d).
- **Visual:** 4 faixas empilhadas rotuladas; chips de nomes técnicos em monoespacado pequeno dentro de cada faixa.
- **Cores/animação:** build camada/clique. Sem imagem gerativa.
- **Erro comum:** IA acrescentar frameworks da moda esta semana (LangChain etc.) — usar **só** o stack do TCC.

### Slide 29 — DIVISOR · Capítulo 5: Desenvolvimento
- **Objetivo didático:** anunciar a virada para o artefato.
- **Texto na tela:** Capítulo 5 — *Desenvolvimento* · subtítulo: "22 anomalias → 24 requisitos → 3 módulos → protocolo de testes"
- **Fala (≈15 s):** "Capítulo 5: o sistema. Nasce de 22 defeitos concretos do código — não de uma ideia abstrata de IA."
- **Visual:** fundo `#0B2C4A`, "5" teal gigante. `Fade` entrada/saída.

### Slide 30 — Cap. 5 · As 22 anomalias em 4 eixos (com exemplos que doem) ★
- **Objetivo didático:** a plateia sai com 4 exemplos memoráveis; o detalhe fica no Apêndice A.
- **Texto na tela:**
  - **Codificação/sistema:** `yield('')` apaga linha não-UTF-8 · ZIP com acento quebra (comando `dkjslq`) · PDF morre em 200 s · ISTEX morre no Docker (`sys.exit()`)
  - **Simetria CSV:** Sniffer só lê 4.094 bytes · `row[:nb_field]` trunca · `row.insert()` desloca coluna · separador `|%|` exigido
  - **Datas/semântica:** "Ano Zero" 1990 gera meses negativos · ano vazio vira "1 d.C." · `"1998 "` (com espaço) é banido · `"NA"→"0"` cria nó fantasma
  - **Amostragem/extratores:** JSON só lê 100 linhas · ID vazio em WOS apaga tudo (deduplicação) · coluna `nombre_de_personnes_` clona linhas · teto de 150 mil sentenças no PubMed
- **Fala (≈90 s):** "Inspecionei o `parser_science_se.py` e cataloguei 22 anomalias, agrupadas em quatro eixos. Escolho uma por eixo para incomodar: a linha inteira apagada quando um byte não é UTF-8. A vírgula do resumo cortando o texto no fim. O ano '1 d.C.' inventado para quem não tinha data — e o '1998 ' com um espaço invisível banido do histórico. E o caso WOS: se os IDs vierem vazios, a deduplicação conclui que todos são cópia e apaga o corpus. Cada uma vira um requisito — é o próximo slide. O catálogo completo, anomalia a anomalia, está no Apêndice A."
- **Conceito simples:** anomalia = regra defensiva que, para não travar, prefere amputar em silêncio.
- **Referência:** Apêndice A (22 anomalias numeradas); Cap. 5, §5.1.
- **Ligação:** Cap. 5, Levantamento de Requisitos (alíneas a–d); Apêndice A.
- **Visual:** grade 2×2 de painéis; exemplo-âncora de cada painel em **negrito vermelho**; código só em fragmentos de 1 linha.
- **Cores/animação:** painel/clique (4 cliques). Sem foto.
- **Interação:** "Qual dessas quatro vocês achariam mais difícil de descobrir sozinhos, só olhando para a rede final?"
- **Erro comum:** IA listar as 22 na tela — **ficam 4 exemplos**; a lista 1–22 vai somente para o backup B1.

### Slide 31 — Cap. 5 · Requisitos: da anomalia ao RF (e os 4 RNFs)
- **Objetivo didático:** mostrar engenharia de requisitos rastreável, sem ler a tabela inteira.
- **Texto na tela:**
  - **24 RFs** — cada um aponta 1 anomalia (ex.: RF01 ← Anom. 1 UTF-8 · RF03 ← truncamento · RF11 ← ID vazio em WOS · RF18 ← `"NA"→"0"`)
  - **4 RNFs:** **privacidade local** (Ollama) · **companion desacoplado** (não mexe no servidor) · **determinístico primeiro** (LLM só no log) · **base auditável 100%** (`forum_topics.*`)
  - Regra de leitura: **Anomalia → RF → Módulo → Teste (TC)**
- **Fala (≈75 s):** "Não se projeta a partir de ideias: projeta-se a partir de requisitos rastreados. Cada anomalia gera um requisito funcional com código — RF01 mira a linha apagada por UTF-8, RF11 mira o ID vazio que apaga o corpus WOS, e assim por diante, até RF24, que guarda a radiografia do arquivo para o RAG usar depois. Os não funcionais são a ética do sistema: local por privacidade, desacoplado por respeito, determinístico onde conta, e auditável porque a base vetorial tem paridade total com os arquivos públicos."
- **Conceito simples:** rastreabilidade = cada botão hoje tem uma certidão de nascimento (a anomalia que o pediu).
- **Referência:** dimensões de Wang em cada RF (Tabela 8); RNFs Tabela 9.
- **Ligação:** Cap. 5, Tabelas 8 (RF01–24) e 9 (RNF01–04) — completas no backup B5.
- **Visual:** cadeia horizontal `Anomalia → RF → Módulo → TC` com 2 exemplos preenchidos; abaixo, 4 selos RNF01–04.
- **Cores/animação:** cadeia entra inteira; exemplos destacam 1/clique. Sem imagem.
- **Erro comum:** IA colar as Tabelas 8–9 inteiras (28 linhas) no slide — **só** os exemplos nomeados; tabela vai para backup.

### Slide 32 — Cap. 5 · Arquitetura: companion app em 3 tempos (antes · depois · pós-falha) ★
- **Objetivo didático:** a plateia desenha o sistema de memória ao fechar o slide.
- **Texto na tela:**
  - **① Antes — *Pre-Flight Profiler*:** drag-and-drop **antes** do upload; semáforo ✓/⚠/✕ com linha+coluna ("Tempo Zero")
  - **② Depois — *Early-Warning Parser*:** lê o `.db` gerado; tabela vazia/`network empty`? alerta já
  - **③ Pós-falha — *Log Explainer & RAG*:** cola o log → busca no fórum/manual → diagnóstico acionável (Ollama)
  - **Costura:** radiografia do Profiler salva na sessão (`st.session_state`) = "Prompt Oculto de Contexto" do RAG
- **Fala (≈90 s):** "O assistente é uma aplicação companheira em Streamlit, local, que nunca toca no servidor. Ele age em três tempos: antes, o Profiler examina o arquivo bruto e acende o semáforo verde, amarelo ou vermelho — dizendo linha e coluna; logo depois da ingestão, o Early-Warning lê o .db e grita se uma tabela crítica nasceu vazia, antes de você perder tempo com rede vazia; e, se algo travar lá em cima, você cola o log e o RAG responde ancorado no histórico do Staff. O truque que costura tudo é simples: a radiografia do primeiro tempo fica guardada na sessão e entra automaticamente no prompt do terceiro — você não precisa redescrever seu arquivo para o modelo."
- **Conceito simples:** companion app = copiloto, não novo piloto: ele não voa o avião, ele lê os instrumentos com você.
- **Referência:** (CORTEXT, 2026) fluxo; RF23/RF24 e RNF02 (Cap. 5).
- **Ligação:** Cap. 5, §5.2 (Tabela 10 + Figura 3); ⚠ **figura provisória** — `images/arquitetura_assistente.png` será substituída pela arte definitiva com ChromaDB/Ollama/`session_state`.
- **Visual:** 3 painéis numerados ①②③ com setas de tempo; ao fundo (discreta, 35%): **figura real** `images/arquitetura_assistente.png`. Se a IA de slides tiver a arte final, ela substitui a provisória **sem** mudar os textos desta tela.
- **Cores/animação:** tempo/clique; semáforo só aqui, com ícone+palavra (✓ OK teal · ⚠ Atenção âmbar · ✕ Bloqueio vermelho). A radiografia entra no último clique, destacada em teal.
- **Erro comum:** IA desenhar setas indo para o servidor do CorText como se o assistente modificasse a plataforma — **tudo local e desacoplado**.

### Slide 33 — Cap. 5 · Implementação: arquivos, estado e telas (honesto)
- **Objetivo didático:** separar o que já roda do que é maquete, sem perder credibilidade.
- **Texto na tela:**
  - ✅ `extract_forum.py` (34 págs. → CSV/JSON/MD) — **rodando e auditado**
  - 🔄 `build_vector_db.py` (chunking por tópico) + `data_quality_profiler.py` + `early_warning_sqlite.py` + `rag_log_explainer.py` + `app_assistant.py` (Streamlit, PT/EN/FR)
  - 🖼 Telas reais: ⧗ [PREENCHER: capturas reais do Profiler e do Log Explainer]
  - ⧗ [PREENCHER: modelo de embeddings · tamanho do chunk · top-k · quantização Ollama · RAM/CPU medidos · system prompt exato · link do repo]
- **Fala (≈75 s):** "Transparência total de bancada: o extrator do fórum já roda e gerou o acervo auditado. Os demais scripts estão em construção modular — Profiler, Early-Warning, RAG e app — e as duas telas que vocês veem ao fundo são maquetes visuais, não capturas. Antes da defesa, substituo por capturas reais e registro os parâmetros que a banca certamente vai perguntar: embeddings, chunk, top-k, modelo e quantização, consumo de máquina e o texto do prompt que proíbe inventar menu. Este slide é o meu compromisso público com o que falta fechar — e quando fechar, ele é atualizado com valores, não com adjetivos."
- **Conceito simples:** placeholder honesto vale mais que screenshot bonito de outro programa.
- **Referência:** Cap. 5, §5.3 (Implementação a–d + notas de elaboração).
- **Ligação:** Cap. 5, §5.3; Figuras 4–5 do TCC são `images/tela_*_placeholder.png` 🖼.
- **Visual:** esquerda: lista de arquivos com selos de estado; direita: as duas imagens-placeholder lado a lado **com faixa diagonal "PLACEHOLDER"** (não removê-la até haver captura real).
- **Cores/animação:** `Fade` dos dois blocos; faixa placeholder em `#B42318`.
- **Erro comum:** IA "melhorar" as telas inventando uma interface realista — **proibido**: placeholder assumido ou captura real.

### Slide 34 — Cap. 5 · Validação: Injeção de Falhas (H1) + Teste A/B (H2) — protocolo ★
- **Objetivo didático:** a plateia entende *como* H1/H2 serão decididas (não o resultado, que é ⧗).
- **Texto na tela:**
  - **Fault Injection (H1):** 22 arquivos corrompidos de propósito (**TC01–TC22**, 1 por anomalia) + controles íntegros → meta **TDP ≥ 80%**
  - **Teste A/B (H2):** 20 chamados reais do Staff · mesmo modelo local, T=0,1 · **vanilla × com RAG** · julgado vs. gabarito do Staff (0–2 em causa, alucinação, acionabilidade = 0–6/caso)
  - **+ oficina UFBA:** sessão prática com questionário curto de usabilidade ⧗
- **Fala (≈90 s):** "A validação tem três frentes. Na injeção controlada, eu crio 22 arquivos doentes de propósito — um por anomalia, cada um pareado com um controle são — e meço a Taxa de Detecção Preventiva do Profiler contra a meta de 80% da H1. No teste A/B, pego 20 chamados reais já resolvidos pelo Staff e rodo o mesmo modelo local, à mesma temperatura, com e sem RAG, julgando contra a resposta verdadeira em três critérios. E fecho com a oficina na UFBA: pesquisadores de verdade usando o Profiler com arquivos ruins e respondendo se a explicação fez sentido. Os protocolos estão fechados; os números, ainda não — e por isso este slide promete método, não resultado."
- **Conceito simples:** injeção de falhas = teste de airbag: estoura-se de propósito, em bancada, para medir o sistema de proteção.
- **Referência:** (HSUEH et al., 1997); (MAJORS, 2022).
- **Ligação:** Cap. 5, §5.4 (Tabela 11 TC01–22; protocolo A/B; avaliação UFBA) → desfecho no Cap. 6 ⧗.
- **Visual:** 2 painéis (H1/H2) + faixa inferior oficina; mini-diagrama `erro real → vanilla ⧗ vs RAG ⧗ → gabarito Staff ✓`.
- **Cores/animação:** painel/clique; selos ⧗ em vermelho contornado sobre os resultados (não sobre o método, que é sólido).
- **Erro comum:** IA preencher TDP/pontuações com valores plausíveis — **os campos ficam `[PREENCHER]` até a rodada real** (Slide 37).

---

## 7. Slides principais — Capítulos 6 e 7: resultados (o que já há) e conclusão

### Slide 35 — Cap. 6 · Resultados empíricos: formatos, Staff e chamados abertos ★
- **Objetivo didático:** três evidências numéricas, cada uma com seu gráfico real.
- **Texto na tela:**
  - **CSV 29,8% · ZIP 28,6% · WOS 22,6%** dominam os 84 chamados diretos
  - Staff intervém em **81,0%** (68/84) — vs. 77,1% nas demais categorias
  - **50% (42/84) seguem "abertos"** sem resolução formal — usuário não confirma nem o conserto
- **Fala (≈90 s):** "Resultados empíricos já consolidados, então posso afirmar sem hesitar. Nos 84 chamados diretos, CSV e ZIP somam quase 60%, seguidos da Web of Science. A intervenção manual do Staff é de 81% — maior que nas outras categorias. E metade dos chamados continua formalmente aberta: nem o usuário consegue atestar que, depois do conserto manual, o banco ficou íntegro. Ou seja, o problema não é só entrar: é saber que entrou certo."
- **Conceito simples:** "aberto" aqui não é preguiça: é incerteza ("corrigi, mas será que voltou tudo?").
- **Referência:** dados (CORTEXT, 2026); Tabela 12 (status) do Cap. 6.
- **Ligação:** Cap. 6, §6.1 (Figuras do TCC 6–8).
- **Visual:** **três figuras reais** lado a lado (não redesenhar): `images/figura2_ranking_formatos.png` · `images/figura3_dependencia_staff.png` · `images/figura4_status_chamados.png`; acima de cada uma, o número em 32 pt.
- **Cores/animação:** build gráfico/clique (3 cliques); números aparecem com seu gráfico. Nada mais.
- **Erro comum:** IA trocar as porcentagens entre gráficos — conferir: ranking é sobre **N=84** diretos; 81% é 68/84; abertos 42/84.

### Slide 36 — Cap. 6 · Custo cognitivo da opacidade: quem sofre, escreve mais ★
- **Objetivo didático:** transformar "é difícil" em medida estatística defensável.
- **Texto na tela:**
  - Medianas de palavras/pergunta: **Derivado 95,0** · Direto 81,5 · Não-parsing 68,5
  - Kruskal-Wallis **H = 15,92 · p < 0,001** · Mann-Whitney (Parsing × resto) **Z = 3,38 · p = 0,0007**
  - Extremo: Tópico #2 — **1.118 palavras** para explicar uma rede vazia cuja causa era vírgula no CSV
- **Fala (≈90 s):** "Meça o sofrimento pela palavra. Quem sofre de Parsing Derivado — o erro que só aparece depois — escreve a mediana de 95 palavras por pergunta, com média de 129,6 e máximo de 1.118: o Tópico #2, em que o pesquisador colou tabelas inteiras após ver 'sua rede está vazia', sem saber que a causa era delimitador corrompido na importação. Os testes não paramétricos confirmam: Kruskal-Wallis com p menor que 0,001 entre os três grupos, e Mann-Whitney separando parsing de todo o resto. Não é impressão: opacidade cobra texto, tempo e vergonha de pedir ajuda."
- **Conceito simples:** p < 0,001 = "se não houvesse diferença real, ver isto por acaso seria menos de 1 em mil".
- **Referência:** (KRUSKAL & WALLIS, 1952); (MANN & WHITNEY, 1947); (EDWARDS, 2010; SAMBASIVAN et al., 2021; BOWKER & STAR, 1999).
- **Ligação:** Cap. 6, §6.1 (Custo Cognitivo, Tabela 13) + Análise e Discussão.
- **Visual:** **figura real** `images/figura5_dispersao_kruskal.png` à esquerda (≥ 55%); à direita, as três medianas em barras-cartão + caixa do Tópico #2.
- **Cores/animação:** gráfico `Fade`; medianas 1/clique; caixa #2 por último em borda vermelha.
- **Erro comum:** IA explicar Kruskal-Wallis em slide paralelo — basta a frase do conceito simples; detalhe estatístico só no backup B6.

### Slide 37 — Cap. 6 · ESTADO ATUAL HONESTO: o que está provado, o que falta medir ★
- **Objetivo didático:** a banca confia no TCC porque ele separa fato de protocolo.
- **Texto na tela (três colunas de estado):**
  - ✅ **PROVADO:** censo 298 tópicos · 66,4% · 81% Staff · formatos · custo cognitivo (p<0,001) · 22 anomalias catalogadas
  - 🔄 **EM EXECUÇÃO:** vetorização da base (Etapa 3) · homologação (Etapa 6) · arte final Fig. 3/fluxo · capturas reais
  - ⧗ **POR MEDIR:** **TDP H1** frente a 80% · **A/B H2** (0–6/caso) · **oficina UFBA** (N, gargalos, questionário) — [PREENCHER com valores reais]
  - **Limitações:** companion desacoplado (cola-se o log) · modelos compactos locais (latência/janela) · só entrada, não as análises seguintes
- **Fala (≈90 s):** "Fecho os resultados separando o que é fato do que é promessa mensurável — porque é assim que ciência séria se defende. Fato: o censo, os 66,4%, os 81%, o custo cognitivo, as 22 anomalias. Em execução: a vetorização, a homologação, as artes finais. Por medir, com lugar reservado neste slide: a taxa de detecção da H1, o placar do A/B da H2 e a oficina na UFBA. As limitações são as mesmas do desenho que vocês viram: o usuário cola o log entre janelas, o modelo local é compacto, e eu audito a porta de entrada — não a interpretação sociológica do conteúdo. Quando os experimentos fecharem, este slide ganha três números e perde três selos de pendência."
- **Conceito simples:** estado do trabalho ≠ estado da promessa: o mapa está pronto; três estradas ainda estão sendo medidas.
- **Referência:** Cap. 6, §6.1–6.2 (notas de elaboração) e Limitações a–c; cronograma Tabela 7 (Cap. 4).
- **Ligação:** Cap. 6 inteiro + Cap. 4, §4.5 — **atualizar antes de apresentar** (a Tabela 7 é plano de 6 meses, não foto do dia).
- **Visual:** três colunas com cabeçalhos coloridos (teal/âmbar/vermelho-contorno); faixa de limitações na base. **Sem imagem gerativa.**
- **Cores/animação:** coluna/clique; os três `[PREENCHER]` piscam? Não — ficam estáticos em vermelho contornado.
- **Erro comum:** IA "completar" H1/H2 com resultados otimistas — é o erro mais grave deste roteiro. **Proibido.**

### Slide 38 — Cap. 7 · Conclusões e as quatro contribuições ★
- **Objetivo didático:** sair com o saldo do TCC em quatro entregas citáveis.
- **Texto na tela:**
  - **1 Empírica/aberta:** 1º mapa censitário das fricções (2014–26) + datasets (`forum_topics.csv` 25 atributos, `.json`, `.md`) + dashboard Streamlit
  - **2 Engenharia/dados:** 22 anomalias do parser → regras determinísticas anti-perda silenciosa
  - **3 IA aplicada:** Profiler + RAG local (Ollama) com "Prompt Oculto" — menos alucinação, sigilo total
  - **4 Epistemológica:** conceito *Staff as Human Parser* + mediação que não invade a interpretação sociológica
- **Fala (≈90 s):** "A conclusão resume em quatro contribuições. Empírica e aberta: o primeiro mapa censitário completo, com dataset público e painel consultável. De engenharia: transformar 22 defeitos do código em regras de prevenção. De IA aplicada: uma arquitetura híbrida — determinístico onde conta, generativo ancorado onde interpreta — local e sem custo de nuvem. E epistemológica: nomear o *Staff as Human Parser* e mostrar que dá para abrir a caixa-preta na dose certa, sem violar a abstração que protege o usuário nem a autonomia do pesquisador social. Se um número ficar desta aula, que seja este: a porta de entrada dos dados científicos também é ciência — e precisa de observabilidade."
- **Conceito simples:** contribuição = o que outros podem reutilizar amanhã (dataset, regras, arquitetura, conceito).
- **Referência:** (WANG, 1996; LEWIS, 2020; BENDER, 2021; JI, 2023; STAR, 1999; EDWARDS, 2010; D'IGNIZIO & KLEIN, 2020) conforme cada contribuição.
- **Ligação:** Cap. 7, Contribuições a–d. ⧗ [PREENCHER: fechar parágrafo H1/H2 no Cap. 7 quando os testes rodarem]
- **Visual:** 4 cartões 2×2 numerados; fundo `#F7F9FC`.
- **Cores/animação:** cartão/clique; nenhum efeito nas conclusões finais.
- **Erro comum:** IA repetir a introdução inteira — aqui só saldo e entregas.

### Slide 39 — Cap. 7 · Trabalhos futuros + encerramento ★
- **Objetivo didático:** terminar com horizonte concreto e abertura para perguntas.
- **Texto na tela:**
  - **Futuros:** ① PR ao front-end oficial (GitLab/LISIS) ② observabilidade pós-entrada (Sashimi, redes…) ③ cópia higienizada sob revisão do usuário ④ generalizar p/ IRaMuTeQ, VOSviewer, Bibliometrix, Gephi
  - **Fecho:** *obrigado* — perguntas?
  - Wellington Miguel de Jesus Silva · UFBA/Instituto de Computação · Orientadora: Profa. Dra. Claudia Gama
- **Fala (≈60 s):** "O futuro natural é virar primeiro um *pull request* à interface oficial, com o LISIS revisando; depois, crescer para as etapas seguintes — leitura distante, Sashimi, redes longitudinais; oferecer, sempre com revisão do pesquisador, uma cópia já higienizada do arquivo; e testar se a arquitetura serve a outras plataformas abertas das humanidades. Agradeço à minha orientadora, Cláudia Gama, à equipe e comunidade CorText — nosso Staff-corpus de doze anos — e à UFBA. Estou à disposição para perguntas, e prometo responder com a mesma transparência do Slide 37: o que eu medi, eu afirmo; o que eu ainda vou medir, eu digo que vou medir."
- **Conceito simples:** trabalho futuro bom = próximo experimento já desenhado, não lista de desejos.
- **Referência:** (ABDO, 2021) Sashimi/Epic Epoch; repositórios GitLab do CorText.
- **Ligação:** Cap. 7, Trabalhos Futuros a–d; agradecimentos da monografia.
- **Visual:** fundo `#0B2C4A`; futuros em 4 chips teal; `logo_ufba_original_hd.png` + agradecimento em branco. Slide de encerramento = este mesmo slide (não criar slide de "obrigado" separado, salvo pedido da banca).
- **Cores/animação:** chips `Fade` sequencial; nada anima depois do "perguntas?".
- **Erro comum:** IA colocar e-mail/link inventado — ⧗ [PREENCHER: e-mail institucional e link público do repo/dataset antes de gerar].

---

## 8. Slides de BACKUP (não apresentar por padrão — só se perguntarem)

### B1 — Apêndice A em 1 slide: as 22 anomalias (mapa completo)
- **Texto na tela:** grade numerada 1–22 com 4 letras de eixo (C codificação · S simetria · T datas/semântica · A amostragem/extratores) + legenda. Sem código.
- **Fala-gatilho (se perguntarem):** "As 22 estão no Apêndice A, uma a uma, com trecho do código, impacto e mitigação — aqui está o mapa por eixo; me digam um número que eu detalho."
- **Ligação:** Apêndice A (`content/apendice_a_diagnostico_infraestrutura.md`); taxonomia de formatos na mesma seção.
- **Visual:** tabela 22 linhas compacta (≥ 18 pt, só backup) ou grade 2 colunas. **Erro comum:** tentar apresentar este slide no fluxo principal.

### B2 — Apêndice B: dataset aberto e dashboard
- **Texto na tela:** `forum_topics.csv` (25 atributos) · `forum_topics_full.json` (JSON-LD íntegro) · `forum_corpus.md` (corpus textual do RAG) · dashboard Streamlit de consulta.
- **Fala-gatilho:** "O mesmo acervo que alimenta o RAG está público em três formatos equivalentes, com dicionário de variáveis — dá para reproduzir cada número desta aula."
- **Ligação:** Apêndice B; RNF04 (paridade 100%).
- **Visual:** 3 ícones de arquivo + seta para "dashboard".

### B3 — Tabela 2 completa: os 10 tópicos mais vistos
- **Texto na tela:** #292 (4.208, fora de parsing — servidor caído) · #280 WOS SQL (3.033) · #269 ISTEX JSON (2.984) · #267 ZIP (2.958) · #247 logs (2.625) · #208 RIS Scopus (2.093) · #203 WOS address vazia (2.031) · #202 PDF (2.028) · #200 ISI (2.012) · #144 ISTEX (1.512). **9/10 são parsing.**
- **Fala-gatilho:** "Se a banca duvidar da relevância coletiva: ordenando por visualizações, nove dos dez mais procurados são de importação/log."
- **Ligação:** Cap. 2, Tabela 2.

### B4 — Tabelas 3–4 completas (trabalhos relacionados × lacuna)
- **Texto na tela:** as duas tabelas do Cap. 3 em versão resumida (3 linhas × colunas principais). **Não** colar a tabela inteira com 5 colunas se a fonte ficar < 16 pt — projetar só as colunas "Limitação" e "Diferencial".
- **Uso:** perguntas de posicionamento científico.

### B5 — Matrizes completas de requisitos e testes
- **Texto na tela:** Tabela 8 (RF01–RF24), Tabela 9 (RNF01–04), Tabela 11 (TC01–TC22) — **uma tabela por exibição**, ativada por pergunta específica ("como o RF11 é testado?" → TC11).
- **Fala-gatilho:** "Cada RF tem TC correspondente na Tabela 11; o gabarito esperado do assistente está na última coluna."

### B6 — Detalhe estatístico (se perguntarem do p-valor)
- **Texto na tela:** medianas/médias/Q3/máximos da Tabela 13 · H = 15,923 (p = 0,00035) · Mann-Whitney Parsing (N=198) × demais (N=100): Z = 3,380 (p = 0,0007) · justificativa não-paramétrica (assimetria positiva das contagens de palavras).
- **Referência:** (KRUSKAL & WALLIS, 1952; MANN & WHITNEY, 1947).

### B7 — Glossário e siglas (1 slide, para a plateia)
- **Texto na tela:** RAG · LLM · STS · ETL · GIGO · WOS/ISI · RIS · LISIS/CNRS/INRAE · *Data Parsing* · *Data Profiling* · *Fault Injection* · *companion app* · *ground truth* — máximo 12 itens, definição de ≤ 8 palavras cada (só abrir se aplateia travar).
- **Ligação:** lista de siglas da monografia (`main.tex` 245–273).

### B8 — Perguntas prováveis da banca (respostas curtas — treinar em voz alta)
1. **"Por que não corrigir o parser do CorText?"** → Escopo deliberado (RNF02): servidor compartilhado, proteção legítima (Parnas/Norman); o assistente é complementar, desacoplado, sem PR forçado — PR é trabalho futuro.
2. **"Por que não usar Pandera/Great Expectations?"** → Exigem programar contratos e desconhecem as 22 regras idiossincráticas; aqui as regras vêm prontas, em interface para não-programadores (Slide 24).
3. **"LLM local não alucina também?"** → Pode — por isso H2 mede alucinação de interface explicitamente (0–2), com prompt restritivo e contexto recuperado; determinístico fica fora do LLM (RNF03).
4. **"E se o fórum/manual não cobrirem o erro?"** → Limitação assumida: o RAG recupera o mais próximo e a radiografia do Profiler contextualiza; fora de cobertura, o diagnóstico deve declarar incerteza em vez de inventar (a medir na oficina).
5. **"Qual a novidade científica se o Profiler é 'só' regra?"** → A novidade é a transferência: catalogar as 22 anomalias reais, convertê-las em requisitos testáveis e articulá-las ao RAG local sob leitura STS — o artefato é o sistema + os datasets abertos.
6. **"Os 66,4% não são artefato da sua classificação?"** → Critérios auditáveis (Tabela 6: formato bruto 62, indexação/UTF-8 50, sintoma de vazio 2, dos 114 derivados) + exemplos nomeados (#2, #203); o disco completo está nos datasets públicos (Apêndice B).

---

## 9. Prompt-mestre (colar na IA geradora de slides)

```text
Você é um designer de apresentações acadêmicas. Monte uma apresentação 16:9
(PowerPoint/Gamma/Canva), slide a slide, EXATAMENTE conforme o roteiro
"roteiro-apresentacao-tcc.md" fornecido, nesta ordem: Slides 1–39 principais
(os ★ são a versão curta) + Backup B1–B8 ao final, fora do fluxo.

DESIGN (não negocie):
- Fundo padrão #F7F9FC; títulos e texto principal #0B2C4A; apoio teal
  #0E7C7B; alerta âmbar #E9A426 (só como preenchimento, com texto #0B2C4A
  dentro); erro/perigo #B42318; rodapé #5A6B7C. Divisores (11, 18, 25, 29)
  e capa/fecho: fundo #0B2C4A, texto branco.
- Fontes: Montserrat Bold nos títulos (alternativa: Calibri Bold) 32–40pt;
  Inter ou Calibri no corpo 24–28pt; rodapé 14pt. Máx. 5 bullets/slide,
  ≤20 palavras cada. 1 ideia por slide. Margens 0,6".
- Rodapé em todo slide de conteúdo: "Wellington Miguel de Jesus Silva ·
  UFBA — Instituto de Computação · Orientadora: Profa. Dra. Claudia Gama"
  + número do slide. Logo UFBA só na capa (1) e no fecho (39).
- Transição padrão Fade 0,4s (Morph apenas 1→2). Bullets: Fade/Fly-In por
  clique, um por vez, ≤0,3s. Figuras reais: Fade na entrada, no máximo um
  zoom de 105% no número-chave. PROIBIDO: GIF, vídeo, loop, som, >2
  animações por slide, animar rodapé/título.
- Texto sobre foto só com overlay escuro ≥60%. Semáforo sempre com
  ícone+palavra (✓ OK / ⚠ Atenção / ✕ Bloqueio), nunca só cor.

IMAGENS:
- Use SOMENTE os PNGs reais do repositório indicados em cada slide, por
  caminho exato (images/figura1_decomposicao.png no slide 16; figura6_
  persistencia.png no 17; figura2_ranking_formatos.png, figura3_
  dependencia_staff.png e figura4_status_chamados.png no 35;
  figura5_dispersao_kruskal.png no 36; fluxo_metodologico.png no 27;
  arquitetura_assistente.png discreta no 32 — é PROVISÓRIA).
- NÃO redesenhe gráficos, NÃO invente telas de software, NÃO inclua
  images/figura1.png. Nas telas do slide 33, mantenha as imagens placeholder
  com a faixa "PLACEHOLDER".
- Imagens de fundo gerativas apenas onde o roteiro pede, sempre no estilo:
  "ilustração editorial plana, fundo #0B2C4A, formas #0E7C7B e #E9A426,
  sem texto, sem letras, sem logotipos, 16:9, minimalista".

FIDELIDADE (inegociável):
- Transcreva títulos, números e frases dos slides como estão no roteiro.
  Não invente resultados, nomes de banca, e-mails, links, modelos ou
  parâmetros. Onde houver ⧗/[PREENCHER], deixe um campo editável visível
  nesse formato exato.
- H1/H2 são hipóteses a testar (metas: TDP ≥80%; A/B 0–6/caso) — nunca
  apresente valores como medidos.
- Notas do apresentador (parágrafo "Fala do apresentador") vão para o campo
  de notas do slide correspondente, não para a tela.
- Referências vão como chip legível no slide (ex.: (LATOUR, 1987)), 14–16pt.

ENTREGA: deck completo com 39 slides + 8 de backup, na ordem do roteiro,
com este prompt aplicado. Se faltar qualquer asset (logo, PNG, captura),
pare e sinalize em vez de substituí-lo por imagem genérica.
```

---

## 10. Checklist pré-apresentação (o que fechar ANTES do dia — na ordem)

### Dados e resultados ⧗ (não apresentar sem isto, ou mantendo ⧗ assumido)
- [ ] Rodar Injeção de Falhas TC01–TC22 → **TDP real** (meta H1: ≥ 80%) + tempo médio de inspeção → preencher Slides **34/37** e §6.1 do TCC.
- [ ] Rodar Teste A/B (20 chamados, vanilla × RAG) → notas 0–6/caso → preencher Slides **34/37** e Cap. 7.
- [ ] Oficina UFBA (data, N, gargalos, síntese do questionário) → Slide **37** (e §4.6 do TCC).
- [ ] Registrar: modelo de embeddings, tamanho de chunk, top-k, modelo/quantização Ollama, RAM/CPU, texto exato do *system prompt*, link público do repositório → Slide **33**.

### Imagens 🖼
- [ ] Substituir `images/arquitetura_assistente.png` pela arte definitiva (3 estágios + ChromaDB + Ollama + `st.session_state`) → Slide **32**.
- [ ] Refazer `images/fluxo_metodologico.png` (acentos + rótulo "Injeção Controlada de Falhas" na Etapa 6) → Slide **27**.
- [ ] Trocar `tela_profiler_placeholder.png` e `tela_rag_placeholder.png` por capturas reais (ou manter a faixa PLACEHOLDER assumida) → Slide **33**.
- [ ] Renumerar legendas das figuras reais na ordem da aula (os arquivos 1–6 **não** seguem a numeração do Cap. 2/6) → Slides **16, 17, 35, 36**.

### Texto e logística
- [ ] Atualizar o cronograma/estados (Tabela 7 do Cap. 4 é plano de 6 meses; conferir Etapa 3/4/5/6 no dia) → Slides **9, 27, 37**.
- [ ] Preencher banca na folha de aprovação (`main.tex` 153–155 `[Nome do Convidado 1/2]`, data `[A definir]`) — **não** vai para a capa, mas vai para o convite/ata.
- [ ] E-mail institucional + link do repo/dataset no Slide **39** (hoje ⧗).
- [ ] Ensaio cronometrado: completa ≈ 45–55 min (Slides 1–39) ou ★ ≈ 25–30 min; gravar 1 vez e cortar 10% da fala.
- [ ] Backup offline: gerar PDF da apresentação + levar este `.md`; testar projetor com as hexadecimais (âmbar sobre branco some em projetor fraco — conferir Slides 23/32).

---

## 11. Texto corrido para ensaio (teleprompter mínimo)

> Minha fala por slide já está escrita no campo "Fala do apresentador" de cada slide — para ensaiar, copie esses parágrafos das seções 4, 5, 6 e 7 **na ordem** para um documento de teleprompter: é o texto corrido completo da aula, sem precisar concatenar nada aqui. Treine primeiro a versão ★ (Slides 1–10, 14, 16, 17, 19, 21, 23, 26, 27, 30, 32, 34–39) e só depois a completa.

---

*Fonte de todos os conceitos, números e figuras: monografia do autor (`content/`, `metadata.yaml`, `references.bib`, `images/`), layout institucional UFBA/EDUFBA (2019). Nenhum resultado experimental (H1/H2/oficina) foi inventado neste roteiro: onde o TCC registra protocolo/placeholder, o slide registra ⧗ PENDENTE com o campo a preencher.*



