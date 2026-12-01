# **TRABALHO DE CONCLUSÃO DE CURSO**

**Assistente de Observabilidade Sociotécnica:**  
*Apoio ao diagnóstico da importação de corpora no CorText Manager com RAG e          Análise de Logs*  
**Autor:** Wellington Miguel de Jesus Silva  
**Documento Técnico de Proposta**

# **1\. Introdução e Contextualização**

O CorText Manager é uma plataforma digital consolidada com mais de 15 anos de desenvolvimento, projetada para auxiliar pesquisadores das ciências sociais e humanidades na exploração de corpora textuais complexos. Mantida por uma equipe multidisciplinar e atendendo a cerca de 1.190 usuários ativos em 492 instituições de 70 países — somando mais de 45 mil computações e centenas de publicações científicas associadas desde 2016 —, a plataforma oferece um ecossistema robusto para o processamento de dados heterogêneos.  
Para sustentar esse volume massivo de requisições, a plataforma busca tratar a vasta heterogeneidade dos dados de pesquisa da melhor forma possível, implementando heurísticas estruturais na etapa inicial de *Data Parsing*. Embora o sistema ofereça flexibilidade — permitindo, por exemplo, que a inferência de separadores tabulares seja ditada manualmente pelo usuário —, a extrema diversidade estrutural das bases brutas coletadas (provenientes de repositórios dinâmicos como Scopus, Factiva, formatos governamentais e mídias sociais) torna o tratamento automatizado um desafio altamente complexo. Assim, mesmo com os esforços contínuos da ferramenta para acomodar múltiplos formatos e codificações textuais, a preparação e a importação de *corpora* frequentemente representam um ponto de dificuldade e fricção técnica para os pesquisadores.  
A presente pesquisa propõe o desenvolvimento e a avaliação de um "Assistente de Observabilidade Sociotécnica" — um protótipo fundamentado em Qualidade de Dados (*Data Profiling*) e Recuperação Aumentada por Geração (RAG) visando mitigar dificuldades na etapa de *Parsing*. A proposta não visa alterar a arquitetura nativa da plataforma, mas oferecer uma camada auxiliar de diagnóstico que identifique inconsistências de formatação antes do processamento e traduza eventuais mensagens opacas de erro de sistema em orientações metodológicas úteis para usuários sem formação nativa em ciência da computação.

# **2\. Evidências e Caracterização do Problema**

A formulação do problema de pesquisa e a justificativa deste trabalho apoiam-se em um levantamento empírico do comportamento da comunidade de usuários da plataforma CorText Manager. Apesar do sucesso de adoção da plataforma e de sua capacidade de processar volumetrias massivas, a etapa inicial de preparação, estruturação e importação de dados — conhecida no sistema como *Data Parsing* — constitui o principal ponto de fricção técnica e metodológica vivenciado pelos pesquisadores. O *Data Parsing* é a etapa obrigatória responsável por converter arquivos brutos heterogêneos (provenientes de repositórios como Scopus, Web of Science, PubMed, Factiva, jornais ou mídias sociais) em um banco de dados relacional SQLite padronizado.  
Para dimensionar a magnitude e a recorrência desse gargalo no ecossistema da plataforma, realizou-se uma auditoria quantitativa no fórum oficial de suporte da comunidade (https\://docs.cortext.net/forum/) por meio do script extrator customizado *extract\_forum.py*. A varredura auditou todo o acervo histórico de discussões públicas (34 páginas da interface oficial), mapeando um corpus de 298 tópicos únicos e mapeando dados de autoria, tempo de resolução, métricas textuais e formatos de entrada.

## **2.1. Distribuição Quantitativa do Suporte e Ampliação do Escopo de Parsing**

A análise da distribuição temática oficial demonstra que a categoria *Data processing* reúne diretamente 84 tópicos (28,2% do acervo). Contudo, a análise epistêmica e semântica das discussões revelou que a categorização oficial subdimensiona a crise de preparação de dados: outros 114 tópicos (38,3%), protocolados formalmente em outras etapas (como *Network mapping* ou *Topic modeling*), decorrem exclusivamente de inconsistências ocultas originadas em *Data Parsing*. Assim, a fricção em *Parsing* atinge na realidade 198 tópicos, englobando 66,4% de todo o suporte do ecossistema. A Tabela 1 sintetiza essa distribuição:

**Tabela 1: Proporção e distribuição dos chamados de suporte no fórum do CorText Manager**

| Escopo de Análise / Categoria | Volume de Tópicos Únicos | Proporção Relativa (%) | Foco Principal de Suporte e Fricção Identificada |
| :---- | :---- | :---- | :---- |
| **Parsing Direto (Data processing)** | 84 tópicos | **28,2%** | Importação direta de *corpora*, falhas de *parsing*, erros em arquivos CSV/ZIP/WOS/Scopus/RIS, *encoding* e delimitadores. |
| **Parsing Indireto / Derivado** | 114 tópicos | **38,3%** | Falhas propagadas para outras etapas (ex.: redes vazias 'network empty', indexação de termos corrompida) decorrentes de erros de parsing não detectados. |
| **Não Relacionado a Parsing** | 100 tópicos | **33,6%** | Dúvidas puramente metodológicas e parametrização avançada de algoritmos. |
| **Total do Acervo Auditado** | **298 tópicos** | **100,0%** | **Panorama completo do acervo histórico auditado do fórum.** |

Os dados empíricos demonstram que a fricção em *Data Parsing* (somando chamados diretos e derivados) afeta 66,4% de toda a demanda de suporte da comunidade. Além disso, a auditoria revelou que 81,0% dos chamados da categoria *Data processing* exigiram intervenção manual direta da equipe técnica (Staff as Human Parser), evidenciando alta dependência operacional para contornar falhas de preparação de dados em um acervo com mais de 791 mil visualizações orgânicas.

## **2.2. Amostragem de Tópicos Recorrentes e Engajamento**

Além do volume expressivo abordado na Tabela 1, a opacidade dos erros gerados pelos servidores agrava o cenário. É comum que pesquisadores relatem travamentos de processos com mensagens ambíguas. Em outros cenários, as falhas ocorrem de maneira silenciosa, resultando em perda de dados invisível para o usuário leigo (como dificuldades relatadas ao importar arquivos RIS ou pastas compactadas). A Tabela 2 apresenta o mapeamento consolidado do Top 10 tópicos mais visualizados de todo o fórum CorText, destacando a predominância avassaladora de dúvidas ligadas direta ou indiretamente ao Data Parsing no topo do engajamento público da comunidade:

**Tabela 2: Amostragem de chamados específicos sobre Data Parsing e falhas de infraestrutura**

| \#ID | Título da Discussão | Views | Categoria Oficial | Relação com Parsing | Causa / Síntese do Atrito |
| :---- | :---- | :---- | :---- | :---- | :---- |
| \#292 | *Cortext seems to be down. Dashboard is not loading.* | 4.208 | Something else | Não Relacionado | Instabilidade temporária no servidor e falha de carregamento da interface do painel. |
| \#280 | *Web of Science (WOS) Corpus \| Expert query \| SQL* | 3.033 | Data processing | Parsing Direto | Consultas complexas e erros de sintaxe SQL/filtros na importação de corpora WOS. |
| \#269 | *troubles parsing json files from ISTEX* | 2.984 | Data processing | Parsing Direto | Incompatibilidade na estrutura JSON aninhada da plataforma ISTEX. |
| \#267 | *How to avoid error message when parsing a zip folder...* | 2.958 | Data processing | Parsing Direto | Estruturas ZIP aninhadas ou com pastas internas incompatíveis. |
| \#247 | *Problem with log files* | 2.625 | Something else | Parsing Indireto | Dificuldade de interpretação de erros em scripts e logs de processamento. |
| \#208 | *Parsing a modified .RIS (Scopus) database* | 2.093 | Data processing | Parsing Direto | Alteração manual de tags/formatos em arquivos .RIS exportados do Scopus. |
| \#203 | *Un paquet de 500 notices WoS produit une table address vide* | 2.031 | Data processing | Parsing Direto | Falha silenciosa de extração do campo de endereços em lotes do WOS. |
| \#202 | *Trouble parsing a PDF corpus* | 2.028 | Data processing | Parsing Direto | Erros no extração de texto e estruturação de arquivos PDF não estruturados. |
| \#200 | *Importing ISI files into CorText* | 2.012 | Data processing | Parsing Direto | Incompatibilidade na exportação de registros em texto plano/ISI da Web of Science. |
| \#144 | *Impossible de parser un corpus istex* | 1.512 | Data processing | Parsing Direto | Erros de codificação/encoding e sintaxe em arquivos brutos ISTEX. |

#  	A análise detalhada do Top 10 tópicos mais visualizados do fórum revela um diagnóstico marcante: 90% das discussões com maior engajamento orgânico da comunidade tratam diretamente ou indiretamente de problemas em Data Parsing. Apenas 1 tópico do Top 10 refere-se a questões de infraestrutura geral (indisponibilidade momentânea do painel). Isso evidencia que os gargalos na importação de corpora constituem a principal fonte de dúvida histórica dos pesquisadores, reafirmando que a validação preventiva via Data Profiling e a interpretação de logs por RAG resolverão diretamente o maior volume de fricções enfrentado pelos usuários.

# **3\. Trabalhos Relacionados**

A literatura recente aponta para a intersecção emergente entre suporte a softwares científicos e modelos de linguagem. No campo da Engenharia de Dados, estudos sobre *Data Profiling* (como os abordados por WANG; STRONG, 1996\) ressaltam a necessidade de validação estrutural prévia (*schema validation*, detecção de anomalias de codificação e auditoria de completude) para prevenir o fenômeno de "dados contaminados" (*data drift*) em pipelines de pesquisa. Paralelamente, no suporte a infraestruturas de código, pesquisas têm demonstrado o sucesso da arquitetura RAG (*Retrieval-Augmented Generation*), validada metodologicamente por Lewis et al. (2020), na injeção de manuais técnicos e discussões de fóruns em Modelos de Linguagem de Grande Escala (LLMs), reduzindo alucinações e gerando respostas precisas para *debugging* de falhas de software.  
Sob a perspectiva dos Estudos de Ciência e Tecnologia (STS), teóricos como Bowker e Star (1999) enfatizam a importância de evidenciar as lógicas de infraestruturas classificatórias. Softwares científicos frequentemente encapsulam decisões metodológicas em seu código-fonte, formando o que Bruno Latour (1987) define como "caixas pretas". Esse distanciamento tecnológico reflete-se na prática empírica: conforme relatado por diversos usuários no fórum do CorText Manager, a opacidade do *parsing* não apenas trava processos, mas tem resultado em perdas silenciosas de dados, onde pesquisadores perdem colunas de matrizes ou sofrem exclusões sem notificações claras do sistema. O desenvolvimento de assistentes de observabilidade alinha-se a esse referencial não apenas como uma ferramenta de TI, mas como um instrumento que confere transparência epistemológica ao usuário.

# **4\. Pergunta de Pesquisa**

Como a integração de técnicas de Data Profiling preventivo e um modelo de Inteligência Artificial baseado em Recuperação Aumentada por Geração (RAG) pode apoiar o diagnóstico de erros na etapa de importação de dados no CorText Manager, auxiliando pesquisadores a superarem fricções na estruturação de seus corpora?

# **5\. Objetivos**

## **5.1. Objetivo Geral**

Desenvolver, documentar e avaliar um protótipo de Assistente de fEngenharia do Caos voltado para a etapa de Data Parsing do CorText Manager, combinando validação algorítmica prévia de matrizes de dados e interpretação de logs via RAG.

## **5.2. Objetivos Específicos**

* Caracterizar o problema de pesquisa mapeando quantitativa e qualitativamente as falhas mais recorrentes de importação, utilizando discussões do fórum de suporte, análise do script legado de parsing e interações com a comunidade.  
* Desenvolver um módulo de Data Profiling em linguagem Python, capaz de inspecionar bases brutas (CSV, RIS, JSON) para detectar preventivamente anomalias de codificação UTF-8, escassez de delimitadores e inconsistências estruturais.  
* Implementar um modelo local de RAG que utilize a documentação oficial da plataforma e o repositório histórico do fórum de dúvidas como base de conhecimento vetorial, integrando-o a um LLM.  
* Avaliar o protótipo por meio da simulação de processamento de matrizes de dados corrompidas, mensurando a precisão dos diagnósticos gerados pelo sistema proposto.

# **6\. Premissas e Hipóteses**

## **6.1. Premissas**

O desenvolvimento metodológico deste estudo assume como verdadeiras as seguintes premissas (que guiarão a viabilidade técnica da pesquisa):

* A etapa de importação de dados constitui, de fato, uma barreira frequente para novos usuários, justificando a adoção de sistemas de apoio.  
* A base de conhecimento pública do CorText (documentação e resoluções no fórum) possui densidade informacional relevante para ancorar a recuperação vetorial de um modelo RAG com eficácia.  
* Os tracebacks produzidos no ambiente local de testes do pesquisador serão estruturalmente análogos aos gerados no servidor de produção.

## **6.2. Hipóteses**

**H1 (Hipótese de Profiling):** A aplicação de scripts prévios de verificação de formatação (Data Profiling) reduz significativamente a submissão de arquivos propensos a falhas silenciosas de truncamento ou inferência errônea de delimitadores pelo parser.  
**H2 (Hipótese de Diagnóstico via IA):** Um modelo de linguagem (LLM) atuando sob a arquitetura RAG (ancorado exclusivamente no fórum e manual do CorText) produz diagnósticos metodologicamente mais precisos e úteis frente a logs de erro de sistema do que um modelo de linguagem genérico sem contexto.

# **7\. Delimitação do Escopo**

Compreendendo a amplitude da plataforma CorText Manager, esta pesquisa estabelece os seguintes limites de atuação:  
O assistente atuará exclusivamente no módulo de entrada e padronização metodológica (Data Parsing), não oferecendo suporte ou diagnósticos para módulos de exploração posterior (como Network Mapping, Topic Modeling ou Demography).  
A ferramenta atuará em nível de infraestrutura de dados (Data Engineering). Ela não realizará análises sociológicas ou interpretações qualitativas sobre o conteúdo dos textos dos usuários, garantindo neutralidade epistemológica.  
O protótipo não visa reescrever ou substituir o código-fonte de parsing do CorText Manager, mas sim operar como um microsserviço independente (uma camada auxiliar) de curadoria e auditoria.

# **8\. Metodologia**

A pesquisa adota uma abordagem aplicada, iterativa e experimental em ciência da computação, dividida em quatro fases estruturadas para construção e validação:  
**Caracterização Metódica do Problema:** Levantamento de dados primários sobre as fricções de entrada. Esta etapa contemplará a análise de logs de execução e categorização das queixas recorrentes no fórum oficial para embasar o escopo técnico do assistente. Adicionalmente, prevê-se a condução de um questionário curto com usuários da Universidade Federal da Bahia (UFBA) durante atividades de introdução à ferramenta, visando obter percepções reais sobre as barreiras iniciais.  
**Construção da Infraestrutura de Conhecimento:** Extração (scraping) e limpeza dos guias de usuário e respostas do fórum do CorText. O material será indexado em um Banco de Dados Vetorial para viabilizar a recuperação de informações de suporte.  
**Engenharia do Protótipo (Profiling e LLM):** Desenvolvimento do algoritmo de Data Profiling em Python (focado em schema validation e detecção de codificação) e parametrização do LLM operando localmente (via Ollama) para cruzar tracebacks de erro com a base vetorial, formando narrativas de diagnóstico.  
**Avaliação e Testes de Software:** Avaliação da acurácia do sistema perante os critérios de sucesso. Os testes serão conduzidos via submissão controlada de corpora contendo falhas intencionais (Engenharia do Caos), baseados nos cenários de erro catalogados na Fase 1\.

# **9\. Resultados Esperados e Critérios de Sucesso**

Espera-se como resultado prático a entrega de um protótipo de software documentado que funcione como prova de conceito viável, incluindo seus códigos-fonte e diretrizes de integração (Pull Request simulado ou real).  
Sob a ótica de métricas de pesquisa, o projeto será considerado bem-sucedido mediante o cumprimento de dois critérios verificáveis:

* **Validação de Profiling:** O módulo for capaz de interceptar e apontar corretamente inconsistências estruturais prévias em pelo menos 80% da amostra de testes simulada com arquivos historicamente incompatíveis.  
* **Assertividade RAG:** Na tradução de exceções e travamentos (erros de servidor), o modelo RAG gerar diagnósticos acionáveis que correspondam à solução metodológica validada no fórum da plataforma, superando a taxa de alucinação e genericidade de LLMs vanilla (testados via Teste A/B de respostas).

# **10\. Trabalhos Futuros**

O desenvolvimento deste projeto abrirá margem para futuras integrações da lógica de Observabilidade Sociotécnica a outros domínios de pesquisa empírica digital. A evolução natural da ferramenta inclui sua implantação em interface visual (Front-End) nativa, acoplada aos servidores de produção da plataforma, além da expansão da auditoria de logs para além da ingestão, englobando cálculos de proximidade (Distant Reading) e análises longitudinais de grafos (Epic Epoch).

# **11\. Referências Bibliográficas** 

ABDO, A. H. et al. Domain-topic models with chained dimensions: Charting an emergent domain of a major oncology conference. **Journal of the Association for Information Science and Technology**, v. 73, n. 8, p. 1184-1203, 2021\.

BOWKER, G. C.; STAR, S. L. **Sorting things out: Classification and its consequences**. Cambridge: MIT Press, 1999\.

LATOUR, B. **Science in action: How to follow scientists and engineers through society**. Cambridge: Harvard University Press, 1987\.

LEWIS, P. et al. Retrieval-augmented generation for knowledge-intensive nlp tasks. **Advances in Neural Information Processing Systems**, v. 33, p. 9459-9474, 2020\.

WANG, R. Y.; STRONG, D. M. Beyond accuracy: What data quality means to data consumers. **Journal of Management Information Systems**, v. 12, n. 4, p. 5-33, 1996\.