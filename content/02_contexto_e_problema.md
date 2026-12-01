# A Plataforma CorText Manager e a Caracterização do Problema

## O CorText Manager e o Processo de *Data Parsing* Hoje

### Arquitetura Geral e Fluxo Operacional do Pesquisador

Concebido no âmbito do laboratório francês LISIS como uma infraestrutura web pública voltada às ciências sociais computacionais e à cientometria, o CorText Manager organiza o trabalho investigativo em espaços de projetos isolados nos quais o usuário submete conjuntos documentais e executa algoritmos analíticos sob demanda [@CorTextPlatform2026; @Abdo2021]. Diferentemente de pacotes estatísticos que exigem programação direta em linguagens como R ou Python, a plataforma disponibiliza uma interface gráfica orientada a formulários parametrizáveis, delegando a execução computacional pesada a servidores remotos e contêineres gerenciados pela biblioteca aberta `cortextlib` [@CorTextGitLab2026].

No fluxo operacional cotidiano do sistema, a jornada metodológica do pesquisador estrutura-se em quatro estágios encadeados:

a) submissão do acervo bruto (*upload*): o usuário carrega na plataforma um arquivo individual ou um diretório compactado no formato `.zip` contendo os registros coletados em bases científicas, portais de imprensa, mídias sociais ou levantamentos próprios [@CorText2026];
b) importação e padronização estrutural (*Data Parsing*): o pesquisador aciona o módulo inicial obrigatório de *Data Parsing*, selecionando no formulário o dialeto correspondente à fonte dos dados, a codificação de caracteres esperada, eventuais separadores de colunas e de campos multivalorados, e a variável de referência temporal;
c) consolidação no banco relacional SQLite: o script analisador processa o insumo bruto e instancia um arquivo único de banco de dados relacional SQLite (extensão `.db`), cujas tabelas armazenam três camadas articuladas de informação — variáveis extraídas literalmente dos documentos originais, variáveis normalizadas pelo analisador sintático (*parser*) e variáveis reservadas para cálculos derivados [@CorText2026];
d) enriquecimento lexical e modelagem analítica: somente a partir desse banco SQLite padronizado o usuário habilita os módulos subsequentes do ecossistema, tais como extração de termos multipalavra (*Terms Extractor*), indexação de dicionários (*Corpus List Indexer*), demografia de metadados, projeção geoespacial, mapeamento de redes heterogêneas (*Network Mapping*) e modelagem hierárquica de domínios e tópicos (*Sashimi*) [@Abdo2021; @CorTextPlatform2026].

Essa arquitetura centrada no SQLite assegura a rastreabilidade empírica entre grafos macroestruturais e documentos individuais [@Abdo2021]. Em contrapartida, ela torna toda a cadeia investigativa estritamente dependente da fidelidade estrutural obtida na etapa inicial de *Data Parsing*.

### Fontes Científicas e Famílias de Formatos Suportados

Para atender à diversidade empírica das humanidades e ciências sociais, o código nativo de *Data Parsing* (`parser_science_se.py`) implementa rotinas extratoras distribuídas em cinco grandes famílias estruturais de formatos (cujo detalhamento técnico integral consta no Apêndice A) [@CorText2026]:

a) formatos bibliométricos e acadêmicos: englobam exportações em texto plano estruturado por marcadores da *Web of Science* (`isi`), arquivos bibliográficos da família `ris` provenientes da Scopus, da EBSCO ou de gerenciadores padrão, e esquemas hierárquicos das ciências biomédicas em XML (`xmlpubmed`, `medline` e `xml` de ensaios clínicos);
b) formatos de imprensa e extração web (*web scraping*): reúnem matrizes jornalísticas exportadas dos portais Factiva (em variações HTML e XML), Europresse, LexisNexis e Reuters, além de extrações estruturadas da API do jornal *The Guardian*;
c) formatos tabulares e semiestruturados de uso geral: compreendem planilhas delimitadas (`csv` e `robust csv`), pastas de trabalho legadas do Microsoft Excel (`xls`), objetos aninhados em `json` e `json` multilinhas voltados a plataformas digitais, bases de patentes (`tips`) e registros sequenciais de mensagens móveis (`SMS`);
d) documentos textuais livres e densos: contemplam arquivos em texto puro (`txt` e `txt-paragraph`), documentos `docx` e lotes em formato `pdf`, os quais são convertidos internamente em texto plano por subprocessos auxiliares no servidor;
e) formatos delegados a contêineres virtualizados externos: incluem acervos do repositório acadêmico francês `istex` e arquivos bibliográficos `nbib`, cujo processamento é repassado pelo script principal a instâncias isoladas em Docker (`docker_wrapper.py`).

### Comportamento Atual de Falhas e Ponto de Inserção da Solução

Diante da necessidade de processar essas cinco famílias de formatos em um ambiente compartilhado por centenas de instituições, o script legado de *Data Parsing* adota duas estratégias internas que determinam seu comportamento atual perante anomalias de entrada (documentadas individualmente nas 22 anomalias do Apêndice A). No primeiro cenário, caracterizado por **degradação estrutural silenciosa**, o código utiliza blocos extensivos de contenção de exceções (`try/except`), truncamentos imperativos de colunas excedentes, preenchimento cego de células faltantes e coerções arbitrárias de valores ausentes. Quando um arquivo contém bytes fora do padrão UTF-8, vírgulas não escapadas ou chaves identificadoras vazias, o analisador absorve o erro sem interromper a tarefa e entrega um banco SQLite aparentemente válido, porém mutilado em suas linhas ou metadados. Como o usuário não recebe alertas sobre essas transformações na tela de importação, a inconsistência propaga-se silenciosamente até provocar falhas tardias ou resultados vazios nos algoritmos de rede e modelagem de tópicos [@Sambasivan2021; @CorText2026].

No segundo cenário, caracterizado por interrupção abrupta com opacidade diagnóstica, anomalias severas — como nomes de arquivos acentuados dentro de pacotes `.zip`, incompatibilidades de escrita nas tabelas SQLite, esgotamento do limite temporal de 200 segundos na conversão de PDFs ou colapso de memória (*Out-of-Memory*) no contêiner Docker do formato ISTEX — forçam o encerramento prematuro do processo. Visando preservar a usabilidade para não programadores e resguardar detalhes internos do servidor, a interface web suprime o rastro técnico da pilha de execução (*stack trace* do Python) ou exibe mensagens genéricas como `"No info in Logs"`, inviabilizando que o pesquisador identifique autonomamente qual regra de formatação foi violada em sua base bruta.

É exatamente nas lacunas deixadas por esses dois comportamentos que se define o ponto de inserção arquitetural do sistema Assistente de Observabilidade Sociotécnica proposto nesta monografia. Operando localmente no computador do pesquisador como uma aplicação companheira (*companion app*) desacoplada dos servidores do LISIS, o software atua em três pontos críticos de mediação: (i) **à montante do envio (*pre-flight*)**, auditando o arquivo bruto via *Data Profiling* determinístico antes que ele seja submetido ao CorText Manager; (ii) **na verificação imediata pós-ingestão**, inspecionando a densidade das tabelas do arquivo `.db` recém-gerado antes da execução de cálculos de rede; e (iii) **no suporte diagnóstico pós-falha**, recebendo os registros de erro (*logs*) copiados pelo usuário e cruzando-os localmente, via arquitetura RAG no Ollama, com a memória histórica de resoluções do fórum e do manual oficial.

## Evidências Empíricas e Caracterização do Problema

### Cobertura Temporal da Auditoria e Perfil Sociotécnico do Fórum

Para dimensionar empiricamente a magnitude e a recorrência das barreiras enfrentadas pelos usuários na etapa de *Data Parsing*, realizou-se uma auditoria quantitativa e qualitativa censitária sobre o fórum oficial de perguntas e respostas da plataforma (`https://docs.cortext.net/forum/`) [@CorText2026]. Por meio do script extrator determinístico `extract_forum.py`, construído com recursos de coleta assíncrona [@Crawl4AI2026], varreram-se integralmente as 34 páginas públicas do repositório de suporte, consolidando a totalidade dos 298 tópicos únicos publicados ao longo de doze anos de funcionamento contínuo do fórum, compreendendo o período entre 2014 e outubro de 2026, sem aplicação de recortes amostrais ou filtros de exclusão.

A análise dos metadados de autoria e do teor das interações permite caracterizar um perfil sociotécnico nitidamente assimétrico entre os dois grupos de atores que compõem a comunidade do fórum [@CorText2026]:

a) perfil dos usuários demandantes: formado predominantemente por cientistas sociais, sociólogos da ciência e da inovação, cientistas políticos, pesquisadores em comunicação, especialistas em bibliometria e pós-graduandos vinculados a universidades e institutos públicos internacionais; trata-se de um público com elevado repertório analítico e interpretativo sobre seus domínios substantivos, mas que em sua maioria não dispõe de treinamento técnico em engenharia de dados, sintaxe SQL, expressões regulares ou depuração de codificação de caracteres;
b) perfil da equipe mantenedora (*Staff*): constituído pelo núcleo de engenheiros de software, arquitetos de sistemas e pesquisadores computacionais do laboratório LISIS responsáveis pelo desenvolvimento dos scripts do CorText Manager, os quais atuam diretamente nos fios de discussão (identificados por marcadores institucionais oficiais) para diagnosticar falhas de infraestrutura, inspecionar projetos e orientar a reestruturação manual de bases de dados.

### Distribuição Quantitativa do Suporte e Critérios do Impacto Indireto

A inspeção da taxonomia nativa do fórum demonstra que a categoria oficial destinada à entrada e preparação de dados (*Data processing*) concentra diretamente 84 tópicos, correspondendo a 28,2% de todo o acervo histórico. Contudo, a leitura técnica e semântica integral das 298 discussões revelou que a classificação atribuída pelo próprio usuário no momento de abertura do chamado subdimensiona substancialmente a incidência real de falhas de importação. Como o *parser* nativo frequentemente silencia exceções de entrada e gera bancos SQLite parcialmente corrompidos, muitos pesquisadores só percebem a anomalia quando executam etapas analíticas posteriores, protocolando o pedido de ajuda em categorias como *Network mapping* ou *Topic modeling*.

Para mensurar esse efeito de propagação — análogo ao que @Sambasivan2021 denominam na literatura de engenharia de dados como cascatas de dados (*data cascades*) —, aplicou-se um protocolo classificatório baseado em três critérios heurísticos auditáveis (detalhados operacionalmente na Seção de Metodologia, Tabela 6): (1) presença explícita de problemas com formatos brutos de exportação (como CSV, RIS, WOS ou lotes ZIP) dentro de categorias analíticas avançadas; (2) falhas associadas à codificação UTF-8 e aos indexadores preliminares de estruturação do *corpus*; e (3) manifestação de sintomas patognomônicos de ingestão vazia ou truncada. Um exemplo emblemático identificado pela auditoria é o Tópico #2 do fórum: embora protocolado na etapa de redes porque o sistema exibia o erro tardio `'network you produced is empty'`, a investigação da equipe técnica comprovou que a causa raiz residia na quebra silenciosa de delimitadores durante o *Data Parsing* inicial do arquivo CSV. De forma semelhante, em relatos como o Tópico #203, a importação de 500 registros da *Web of Science* concluía sem mensagens de falha, mas entregava uma tabela relacional de endereços (`address`) completamente vazia, inviabilizando análises espaciais subsequentes [@CorText2026].

A aplicação rigorosa desses critérios identificou 114 tópicos adicionais (38,3% do acervo total) cujos erros eclodiram em módulos posteriores mas decorreram exclusivamente de inconsistências originadas no *Data Parsing* (classificados como *Parsing* Indireto ou Derivado). Somadas as ocorrências diretas e derivadas, constata-se que a fricção na importação e estruturação de *corpora* atinge **198 tópicos únicos, representando 66,4% de toda a demanda histórica de suporte** do ecossistema CorText Manager, conforme consolidado na Tabela 1 e ilustrado na Figura 1.

| Escopo de Análise / Categoria | Volume de Tópicos Únicos | Proporção Relativa (%) | Foco Principal de Suporte e Fricção Identificada |
| :--- | :---: | :---: | :--- |
| *Parsing* Direto (*Data processing*) | 84 tópicos | 28,2% | Importação direta de *corpora*, falhas de *parsing*, erros em arquivos CSV, ZIP, WOS, Scopus e RIS, codificação e delimitadores. |
| *Parsing* Indireto / Derivado | 114 tópicos | 38,3% | Falhas propagadas para outras etapas (como redes vazias *network empty* e indexação corrompida) decorrentes de erros de *parsing* não detectados na entrada. |
| Não Relacionado a *Parsing* | 100 tópicos | 33,6% | Dúvidas estritamente metodológicas e parametrização avançada de algoritmos analíticos sobre bancos íntegros. |
| Total do Acervo Auditado | 298 tópicos | 100,0% | Panorama censitário completo do acervo histórico do fórum oficial (2014–2026). |

*Fonte: Elaborado pelo autor a partir dos dados auditados do fórum oficial (2026).*

![Decomposição analítica do acervo do fórum CorText Manager demonstrando o escopo expandido de *Data Parsing* (66,4% de fricção total)](images/figura1_decomposicao.png)
*Fonte: Elaborado pelo autor a partir dos dados auditados do fórum oficial (2026).*

### Dependência Operacional (*Staff as Human Parser*) e Persistência Longitudinal

Os dados empíricos sintetizados na Tabela 1 e na Figura 1 evidenciam que dois terços das dificuldades enfrentadas pela comunidade concentram-se na porta de entrada da plataforma. Além da expressividade volumétrica, o cruzamento dos registros de autoria das respostas revelou que **81,0% dos chamados na categoria *Data processing* (68 de 84 tópicos) demandaram intervenção manual direta dos desenvolvedores do LISIS**, em um acervo público que soma mais de 791 mil visualizações acumuladas [@CorText2026].

Para qualificar teoricamente essa dinâmica operacional, cunha-se e conceitua-se neste trabalho o fenômeno de ***Staff as Human Parser*** (equipe técnica atuando como analisador humano). Fundamentado na sociologia das infraestruturas e na ecologia do trabalho invisível e de articulação (*articulation work*) propostas por @Star1999 e @Bowker1999, em diálogo com as categorias de fricção de dados (*data friction*) de @Edwards2010 e de trabalho invisível de limpeza de dados (*data janitor work*) de @DIgnazio2020 e @Sambasivan2021, o conceito de *Staff as Human Parser* descreve o arranjo sociotécnico compensatório no qual especialistas humanos de manutenção assumem repetidamente o papel cognitivo que caberia a uma camada automatizada de observabilidade diagnóstica. Diante de registros de sistema opacos e truncamentos silenciosos, os engenheiros da plataforma veem-se compelidos a solicitar acesso aos projetos dos usuários, abrir planilhas corrompidas e decodificar *tracebacks* manualmente para viabilizar o prosseguimento das pesquisas.

Adicionalmente, a distribuição temporal dos chamados ao longo dos doze anos auditados (2014 a 2026), apresentada na Figura 2, comprova que essa dependência não constitui um evento pontual restrito a uma atualização isolada do software, mas configura um desafio estrutural persistente imposto pela renovação contínua de usuários e pelas constantes alterações nos formatos externos de exportação bibliográfica.

![Persistência longitudinal da fricção em *Data Parsing* no fórum oficial do CorText Manager (2014 a 2026)](images/figura6_persistencia.png)
*Fonte: Elaborado pelo autor a partir dos dados auditados do fórum oficial (2026).*

### Tópicos de Suporte com Maior Volume Acumulado de Visualizações

A relevância coletiva das dificuldades de importação confirma-se também pela análise da contagem histórica de visualizações registradas em cada fio de discussão, indicador que reflete a frequência com que outros pesquisadores recorrem às postagens existentes ao enfrentarem falhas semelhantes. Ao ordenar todo o acervo do fórum pelo volume acumulado de acessos, verifica-se que nove entre os dez tópicos mais visualizados da história da plataforma (90% da amostra de topo) tratam direta ou indiretamente de problemas em *Data Parsing* e interpretação de arquivos de *log*, restando apenas um registro associado à indisponibilidade momentânea do servidor web. A Tabela 2 detalha os dez chamados com maior número de visualizações no fórum oficial.

| ID | Título da Discussão no Fórum Oficial | Visualizações | Categoria Oficial | Relação com *Parsing* | Causa Raiz / Síntese do Atrito Reportado |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #292 | *Cortext seems to be down. Dashboard is not loading.* | 4.208 | *Something else* | Não Relacionado | Instabilidade temporária no servidor e falha de carregamento da interface do painel. |
| #280 | *Web of Science (WOS) Corpus \textbar{} Expert query \textbar{} SQL* | 3.033 | *Data processing* | *Parsing* Direto | Consultas complexas e erros de sintaxe SQL e filtros na importação de *corpora* WOS. |
| #269 | *troubles parsing json files from ISTEX* | 2.984 | *Data processing* | *Parsing* Direto | Incompatibilidade na estrutura JSON aninhada exportada da plataforma ISTEX. |
| #267 | *How to avoid error message when parsing a zip folder...* | 2.958 | *Data processing* | *Parsing* Direto | Estruturas de arquivos ZIP aninhadas ou com subpastas internas incompatíveis. |
| #247 | *Problem with log files* | 2.625 | *Something else* | *Parsing* Indireto | Dificuldade de interpretação de erros em scripts e registros (*logs*) de processamento. |
| #208 | *Parsing a modified .RIS (Scopus) database* | 2.093 | *Data processing* | *Parsing* Direto | Alteração manual de marcadores (*tags*) e formatos em arquivos RIS exportados da Scopus. |
| #203 | *Un paquet de 500 notices WoS produit une table address vide* | 2.031 | *Data processing* | *Parsing* Direto | Falha silenciosa de extração do campo de endereços em lotes da *Web of Science*. |
| #202 | *Trouble parsing a PDF corpus* | 2.028 | *Data processing* | *Parsing* Direto | Erros na extração de texto e estruturação de arquivos em *Portable Document Format* (PDF). |
| #200 | *Importing ISI files into CorText* | 2.012 | *Data processing* | *Parsing* Direto | Incompatibilidade na exportação de registros em texto plano (*Institute for Scientific Information* ou ISI). |
| #144 | *Impossible de parser un corpus istex* | 1.512 | *Data processing* | *Parsing* Direto | Erros de codificação (*encoding*) e sintaxe em arquivos brutos provenientes do ISTEX. |

*Fonte: Elaborado pelo autor a partir dos dados auditados do fórum oficial (2026).*

O panorama empírico consolidado nas Tabelas 1 e 2 evidencia que os atritos na estruturação inicial de arquivos e a dificuldade de leitura dos registros de execução constituem a principal barreira histórica vivenciada pelos usuários do CorText Manager. Esse diagnóstico empírico delimita com precisão o problema sociotécnico investigado e estabelece a necessidade de fundamentar teoricamente, no capítulo a seguir, os mecanismos de Qualidade de Dados, de Recuperação Aumentada por Geração e de Estudos de Ciência e Tecnologia capazes de embasar uma solução auxiliar submetida a validação experimental.
