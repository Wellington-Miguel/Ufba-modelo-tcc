# Metodologia

## Premissas, Hipóteses e Delimitação do Escopo

### Premissas da Investigação

O delineamento metodológico e experimental deste estudo assume como condições de contorno três premissas verificáveis que sustentam sua viabilidade técnica:

a) relevância empírica da barreira de entrada: a etapa de importação e padronização estrutural (*Data Parsing*) constitui um obstáculo recorrente para usuários da plataforma CorText Manager — condição corroborada pelo levantamento censitário apresentado no Capítulo 2 (66,4% dos tópicos do fórum) —, justificando o desenvolvimento de instrumentos auxiliares de apoio diagnóstico;
b) densidade informacional da memória comunitária: o acervo público do CorText Manager, composto pelo guia oficial de usuário e pelas resoluções históricas fornecidas pela equipe do LISIS no fórum ao longo de doze anos, detém cobertura técnica suficiente para ancorar com eficácia a recuperação semântica de um modelo RAG;
c) equivalência estrutural dos rastros de execução: as exceções e rastros de pilha (*tracebacks*) observados em ambiente controlado de homologação a partir das rotinas do script `parser_science_se.py` guardam correspondência estrutural com os eventos que originam falhas e registros de erro nos servidores de produção da plataforma.

### Hipóteses de Pesquisa Vinculadas aos Objetivos Específicos

A partir do desdobramento analítico da pergunta de pesquisa realizado ao final do Capítulo 3, a investigação estrutura-se para submeter a teste empírico duas hipóteses diretamente vinculadas aos objetivos específicos do trabalho:

a) **H1 — Hipótese de *Profiling* Preventivo** (vinculada aos Objetivos Específicos `a)`, `c)` e `e)`): a aplicação prévia de rotinas determinísticas de verificação estrutural e de formatação (*Data Profiling*), parametrizadas segundo as regras internas do analisador do CorText Manager, é capaz de interceptar e apontar corretamente a linha, a coluna ou a anomalia de esquema em pelo menos 80% de uma bateria controlada de arquivos historicamente incompatíveis antes da ocorrência de truncamentos silenciosos ou falhas de ingestão no banco SQLite;
b) **H2 — Hipótese de Diagnóstico via RAG Local** (vinculada aos Objetivos Específicos `b)`, `d)` e `e)`): um Modelo de Linguagem de Grande Escala executado localmente sob a arquitetura RAG — ancorado exclusivamente na documentação oficial, nas resoluções históricas do *Staff* no fórum e no resumo estrutural gerado pelo *Data Profiler* — produz diagnósticos frente a registros de erro de sistema com maior corretude técnica da causa raiz, menor incidência de alucinação de interface e maior acionabilidade metodológica do que o mesmo modelo de linguagem operando em configuração genérica (*vanilla*) sem contexto.

### Delimitação Formal do Escopo

Compreendendo a amplitude arquitetural do ecossistema CorText Manager e visando assegurar o rigor metodológico e a exequibilidade do projeto, estabelecem-se três limites formais de escopo para o sistema desenvolvido:

a) atuação circunscrita à etapa de entrada (*Data Parsing*): o software atua especificamente na inspeção preventiva dos arquivos brutos de entrada, na verificação imediata do banco SQLite recém-gerado e na tradução de registros de falha associados à ingestão, não abrangendo diagnósticos sobre escolhas estatísticas ou parametrizações de módulos analíticos posteriores (tais como *Network Mapping*, *Topic Modeling*, *Distant Reading* ou *Demography*);
b) neutralidade epistemológica na camada de engenharia de dados: a aplicação opera estritamente sobre metadados estruturais, codificação e registros técnicos (*Data Engineering*), mantendo total abstenção quanto a análises sociológicas, sumarizações temáticas ou interpretações qualitativas sobre o conteúdo substantivo dos textos dos pesquisadores;
c) operação complementar como aplicação auxiliar desacoplada: o sistema entrega um microsserviço local independente (*companion app*) dedicado à curadoria prévia e à explicabilidade de *logs*, preservando sem modificações o código-fonte em operação nos servidores oficiais do CorText Manager.

## Classificação da Pesquisa

Quanto à sua natureza, a presente investigação classifica-se como uma pesquisa aplicada e de desenvolvimento tecnológico em Sistemas de Informação e Ciência da Computação, orientada à concepção e avaliação de um artefato de software voltado a um problema concreto vivenciado por uma comunidade científica internacional. Quanto à abordagem do problema, caracteriza-se como um estudo quali-quantitativo (métodos mistos). A vertente quantitativa expressa-se na auditoria estatística censitária do acervo histórico do fórum de suporte, na mensuração não paramétrica do esforço descritivo dos usuários pelos testes de Kruskal-Wallis e Mann-Whitney [@Kruskal1952; @Mann1947] e na aferição objetiva das taxas de detecção nos testes do software. A vertente qualitativa manifesta-se na dissecação epistemológica das rotinas defensivas do código legado sob o referencial de STS [@Latour1987; @Bowker1999] e na avaliação da clareza pedagógica das orientações produzidas pela arquitetura RAG.

Quanto aos objetivos metodológicos, o trabalho articula um estágio exploratório e descritivo — consubstanciado no mapeamento das 22 anomalias arquiteturais do analisador sintático e na catalogação empírica dos chamados do fórum — a um delineamento experimental de engenharia de software. O estágio experimental concretiza-se na implementação modular de um sistema de código aberto e em sua validação controlada por meio de técnicas de Injeção Controlada de Falhas (*Fault Injection*) [@Hsueh1997] e de experimentação comparativa (Teste A/B), garantindo reprodutibilidade científica e independência operacional em relação à infraestrutura de produção mantida na França.

## Etapas do Projeto

Para assegurar o atendimento sequencial dos cinco objetivos específicos propostos, o percurso metodológico foi organizado em seis etapas interdependentes.

> **[Nota de elaboração — Figura síntese do percurso metodológico]** Pretendo incluir neste ponto um fluxograma autoral conectando visualmente as seis etapas do projeto (da inspeção do `parser_science_se.py` e extração do fórum até a validação por Injeção Controlada de Falhas e Teste A/B). *O que preciso fechar antes da versão final:* refazer a arte definitiva corrigindo a codificação de acentos e atualizando o rótulo da Etapa 6 para *Injeção Controlada de Falhas*, mantendo a identidade visual das demais ilustrações do trabalho.

### Etapa 1: Fundamentação Interdisciplinar e Análise Arquitetural do Código Legado

A etapa inicial compreendeu a consolidação do referencial teórico articulando Qualidade de Dados [@Wang1996; @Naumann2014], RAG e Observabilidade [@Lewis2020; @Majors2022] e Estudos de Ciência e Tecnologia [@Latour1987; @Bowker1999; @Edwards2010; @Abdo2021]. Paralelamente, executou-se a inspeção estática detalhada do código-fonte em linguagem Python responsável pela rotina de *Data Parsing* do CorText Manager (`parser_science_se.py`). Essa análise algorítmica rastreou todo o caminho dos dados desde a leitura em disco até a inserção nas tabelas SQLite, mapeando os blocos de contenção de exceções (`try/except`), os limites estáticos de leitura em bytes e linhas, as coerções temporais e as expressões regulares que originam perdas silenciosas de inscrições científicas.

### Etapa 2: Engenharia de Extração e Auditoria Empírica do Fórum Oficial

Com a finalidade dupla de caracterizar empiricamente o problema e construir a base factual da memória técnica do assistente, implementou-se um processo determinístico de raspagem integral (*web scraping*) do fórum oficial de suporte (`https://docs.cortext.net/forum/`) [@CorText2026; @Crawl4AI2026]. A coleta e o enriquecimento estrutural foram executados pelo script `extract_forum.py`, dividido em três fases auditáveis que asseguraram cobertura censitária de 100% do acervo público (298 tópicos únicos distribuídos em 34 páginas, de 2014 a 2026), conforme sintetizado na Tabela 5.

| Fase Metodológica | Mecanismo Técnico Empregado | Garantia de Integridade e Cobertura |
| :--- | :--- | :--- |
| Fase 1: Varredura Sequencial | Iteração sequencial estrita da listagem oficial: páginas `/page/1/` a `/page/34/`. | Cobertura total de 298 tópicos únicos: páginas 1 a 33 (9 tópicos cada) e página 34 (1 tópico), com zero filtros e zero duplicatas. |
| Fase 2: Extração Profunda | Requisições assíncronas concorrentes via biblioteca `aiohttp` com semáforo controlado e novas tentativas (*retries*) automáticas. | Captura de marcações semânticas JSON-LD Schema do WordPress (datas exatas em ISO 8601), dúvida na íntegra e vetor completo de respostas. |
| Fase 3: Enriquecimento | Detecção de autores oficiais do laboratório LISIS (insígnias de *Staff* do CorText) e cálculo automatizado de métricas textuais. | Paridade de 100%: sincronização simultânea nos arquivos `forum_topics_full.json`, `forum_topics.csv` e `forum_corpus.md`. |

*Fonte: Elaborado pelo autor (2026).*

Para classificar com rigor reprodutível os chamados cujas falhas nasceram na importação mas só foram percebidas pelos pesquisadores em módulos posteriores (*Parsing* Indireto ou Derivado, correspondente a 114 tópicos ou 38,3% do acervo total apresentado no Capítulo 2), definiram-se três regras heurísticas de elegibilidade aplicadas sobre o conteúdo semântico das postagens fora da categoria *Data processing*. A Tabela 6 explicita os critérios analíticos e sua participação relativa.

| Critério Analítico de Elegibilidade | Tópicos Afetados | Evidência Heurística e Regras Aplicadas na Classificação |
| :--- | :---: | :--- |
| Critério 1: Manipulação de Formato Bruto Heterogêneo | 62 tópicos (54,4% dos derivados) | Tópicos alocados em outras categorias que contêm menção explícita a arquivos e dialetos externos (CSV, ZIP, Scopus, WOS, RIS, Factiva, PubMed, Excel), lidando com problemas de separadores ou marcadores bibliográficos. |
| Critério 2: Indexação, *Parsing* e Codificação em Outras Etapas | 50 tópicos (43,9% dos derivados) | Discussões mencionando expressamente ferramentas de estruturação preliminar (*Corpus Terms Indexer*, *Corpus List Indexer*, *upload*, *encoding* UTF-8, *subcorpus*) durante a execução de etapas de mineração de texto ou redes. |
| Critério 3: Sintomas Patognomônicos de *Corpus* Vazio ou Corrompido | 2 tópicos (1,8% dos derivados) | Chamados reportando o sintoma clássico de ingestão quebrada: geração de redes vazias (`network you produced is empty` ou `reseau vide`) e ausência de registros (*logs*) devido a colunas obrigatórias vazias. |

*Fonte: Elaborado pelo autor (2026).*

### Etapa 3: Construção e Vetorização da Base de Conhecimento Local

Concluída a extração e higienização do acervo do fórum (`forum_corpus.md`), esta etapa agrega a documentação oficial da plataforma (*CorTexT Manager Comprehensive Documentation and User Guide*). Os textos unificados passam por limpeza de marcações residuais, segmentação em blocos semânticos (*chunking*) que preservam a unidade lógica entre a dúvida do pesquisador e a resolução validada pelo *Staff*, e transformação em vetores densos (*embeddings*) armazenados localmente em um Banco de Dados Vetorial, viabilizando consultas por similaridade semântica sem conexão externa.

### Etapa 4: Desenvolvimento dos Módulos *Pre-Flight Data Profiler* e *Early-Warning Parser*

Esta etapa dedica-se à engenharia determinística do sistema em linguagem Python, utilizando a biblioteca Pandas e verificadores sintáticos para auditar preventivamente as matrizes brutas (CSV, RIS, WOS, JSON, XML, HTML e pacotes ZIP) antes do envio ao CorText Manager. O módulo verifica conformidade UTF-8, simetria colunar de delimitadores, unicidade de identificadores, consistência cronológica e integridade de cabeçalhos. Complementarmente, constrói-se o módulo pós-ingestão (*Early-Warning Parser*) para inspecionar as tabelas do arquivo SQLite (`.db`) recém-criado, alertando sobre colunas críticas zeradas antes da execução de algoritmos de rede.

### Etapa 5: Integração do Módulo *Log Explainer* e Arquitetura RAG via Ollama

Nesta etapa realiza-se a orquestração local de um Modelo de Linguagem de Grande Escala de pesos abertos (*open-weights*) por meio da plataforma Ollama. Implementa-se a engenharia de comando restritiva (*prompt engineering*) do módulo RAG, encarregada de receber o registro de erro (*log* ou *stack trace*), acoplá-lo automaticamente ao diagnóstico estrutural prévio emitido pelo *Data Profiler* na mesma sessão e recuperar os casos correspondentes no Banco de Dados Vetorial, apresentando orientações corretivas claras na interface da aplicação companheira (*companion app*).

### Etapa 6: Homologação por Injeção Controlada de Falhas, Avaliação e Documentação

A etapa final compreende a execução do protocolo experimental de verificação das hipóteses H1 e H2. Aplica-se inicialmente a técnica de Injeção Controlada de Falhas (*Fault Injection*) [@Hsueh1997] mediante a submissão sistemática de 22 arquivos sinteticamente corrompidos (*Corpus* de Falhas Controladas) para aferir a taxa de detecção preventiva do *Profiler* (teste de H1), seguida pelo Teste A/B cego comparando o sistema com RAG local frente ao mesmo LLM em configuração *vanilla* sobre 20 chamados reais resolvidos pelo *Staff* (teste de H2). Encerram-se as atividades com a sessão prática de avaliação junto a usuários na UFBA, a documentação técnica segundo os padrões abertos do ecossistema CorText e a consolidação desta monografia.

## Ferramentas e Tecnologias

A seleção do conjunto tecnológico orientou-se pelos requisitos de código aberto, reprodutibilidade científica, execução local privada e ausência de custos de licenciamento ou tarifação em nuvem, distribuindo-se em quatro camadas:

a) linguagem de programação e auditoria de dados: adota-se o Python (versão 3.10 ou superior) pela compatibilidade direta com os repositórios de métodos do CorText Manager [@CorTextGitLab2026]; para as verificações determinísticas do *Pre-Flight Data Profiler* e do *Early-Warning Parser*, utilizam-se as bibliotecas Pandas (inspeção tabular, tipagem e captura de `ParserError`), `sqlite3` (leitura de metadados relacionais do banco `.db`), `re` (avaliação preventiva de expressões regulares), `zipfile` (inspeção de caminhos e caracteres acentuados em pacotes compactados) e `chardet` / `codecs` (validação estrita de fluxos de bytes UTF-8 e Windows-1252);
b) extração assíncrona e análise estatística: na construção do extrator `extract_forum.py`, empregaram-se `aiohttp` (controle assíncrono com semáforos e *retries*), Crawl4AI (v0.9.x) [@Crawl4AI2026] e leitores de metadados estruturados JSON-LD Schema; para os testes não paramétricos de Kruskal-Wallis e Mann-Whitney e geração das visualizações estatísticas, utilizaram-se `scipy.stats`, `numpy`, `matplotlib` e `seaborn` [@Kruskal1952; @Mann1947];
c) inteligência artificial local e banco vetorial: a inferência local dos modelos de linguagem é gerenciada via Ollama, habilitando a execução em máquina local (*on-premises*) de modelos compactos de pesos abertos como Llama 3 (8B), Mistral (7B) ou Phi-3 Mini (3.8B); a indexação dos *embeddings* e a recuperação por similaridade de cosseno do módulo RAG são operadas localmente via ChromaDB integrado em Python;
d) interface gráfica e ciência aberta: a interface visual da aplicação companheira (*companion app*) e o painel interativo de exploração do conjunto de dados do fórum são implementados com o *framework* Streamlit, oferecendo área reativa de arrastar e soltar (*Drag and Drop*), com versionamento público no GitHub.

## Interação com Equipe Técnica e Usuários

Embora os experimentos de Injeção de Falhas e de Teste A/B garantam validação autônoma e reprodutível do software a partir do código-fonte e do histórico documental já coletados, a metodologia incorpora três frentes de articulação sociotécnica com o ecossistema da plataforma:

a) ancoragem na práxis da equipe mantenedora (*Staff*): ao indexar as respostas técnicas redigidas pelos desenvolvedores do laboratório LISIS ao longo de doze anos (nos quais o *Staff* atuou diretamente em 81,0% dos tópicos de *Data processing*), o sistema adota o conhecimento validado pelos próprios engenheiros da plataforma como referência primária (*ground truth*) do motor RAG;
b) observação prática e questionário com usuários na UFBA: prevê-se a aplicação de uma oficina experimental com estudantes e pesquisadores da Universidade Federal da Bahia (UFBA) durante atividades de introdução ao CorText Manager; os participantes empregarão o sistema Assistente de Observabilidade Sociotécnica para inspecionar bases com anomalias estruturais e interpretar mensagens de erro, respondendo a um questionário curto estruturado acerca das barreiras iniciais de importação e da utilidade pedagógica dos diagnósticos gerados;
c) alinhamento para contribuição de código aberto (*Pull Request*): a organização modular dos scripts, arquivos de configuração (`.yaml`) e guias de uso (`README.md`) segue as convenções de engenharia dos repositórios públicos do CorText no GitLab [@CorTextGitLab2026], preparando o software para submissão formal ou disponibilização comunitária junto aos mantenedores da plataforma.

> **[Nota de elaboração — Registro da oficina na UFBA e contato com a equipe CorText]** Assim que eu concluir a rodada prática com estudantes/pesquisadores na UFBA, vou fechar esta seção relatando como ocorreu a dinâmica de uso do assistente. *Informações que preciso anotar na aplicação:* data da sessão e total de participantes ($N$), principais gargalos observados quando testaram bases corrompidas, síntese das respostas do questionário curto sobre clareza dos diagnósticos e o registro do envio da contribuição aberta (*Pull Request* ou comunicação técnica no GitLab) aos mantenedores do LISIS.

## Cronograma

O planejamento executivo distribui-se ao longo de seis meses de atividades, relacionando diretamente as seis etapas metodológicas descritas aos marcos de desenvolvimento e validação da monografia, conforme detalhado na Tabela 7.

| Atividades / Etapas Metodológicas | Mês 1 | Mês 2 | Mês 3 | Mês 4 | Mês 5 | Mês 6 | Status Atual |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Etapa 1: Fundamentação Teórica (Qualidade de Dados, RAG e STS) e Análise do Código Legado | X | X | | | | | Concluído |
| Etapa 2: Engenharia de Extração (`extract_forum.py`) e Auditoria Estatística do Fórum Oficial | | X | X | | | | Concluído |
| Etapa 3: Construção, Limpeza e Vetorização da Base de Conhecimento Local (Fórum + Guia Oficial) | | | X | X | | | Em execução |
| Etapa 4: Desenvolvimento dos Módulos *Pre-Flight Data Profiler* e *Early-Warning Parser* (Python/Pandas) | | | | X | X | | Planejado |
| Etapa 5: Integração do Módulo *Log Explainer & RAG* via Ollama e Interface *Companion App* | | | | X | X | | Planejado |
| Etapa 6: Testes por Injeção de Falhas, Teste A/B, Avaliação na UFBA e Redação Final do TCC | | | | | X | X | Em execução |

*Fonte: Elaborado pelo autor (2026).*
