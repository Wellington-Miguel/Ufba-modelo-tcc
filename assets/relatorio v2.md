# Relatório Técnico de Comentários e Revisões do Documento

**Documento:** *V2 - Assistente de Observabilidade Sociotécnica*  
**Autor:** Wellington Miguel de Jesus Silva  
**Revisora/Comentadora:** Profª. Claudia Gama  
**Total de Apontamentos Identificados:** 26 comentários em 27 interações

-----

## 1\. Diretriz de Reestruturação Macro do Trabalho

  * **ID do Comentário:** `doco.DEpKCN4aWt3INwoRJK3zTg`
  * **Trecho Selecionado:** `# **TRABALHO DE CONCLUSÃO DE CURSO**`
  * **Autor e Data:** Claudia Gama (2026-11-17)
  * **Diagnóstico da Revisora:** O documento apresenta um problema de encadeamento lógico dos temas. O leitor é exposto ao problema, à solução e aos termos técnicos antes de compreender a plataforma CorText Manager e o funcionamento atual do *parsing*.
  * **Plano de Reorganização Recomendado:**
    1.  **Introdução:** Contextualização descritiva do CorText, problema em 1 a 2 frases, lacuna/proposta do assistente, definição de "observabilidade sociotécnica", Pergunta de Pesquisa, Objetivos e estrutura do documento.
    2.  **O CorText e o parsing hoje (Nova Seção):** Funcionamento da plataforma, fluxo de uso, *Data Parsing*, formatos/fontes suportados, comportamento de falhas e ponto de inserção do assistente.
    3.  **Evidências e caracterização do problema:** Auditoria empírica, critérios de classificação (direto/indireto/não relacionado), Tabela 1 e tipos de falha com exemplos (sem antecipar conclusões sobre a solução).
    4.  **Fundamentação e trabalhos relacionados:** Data Profiling, RAG, observabilidade sociotécnica, comparação com soluções existentes e sintese da lacuna.
    5.  **Hipóteses, premissas e escopo:** Formulação testável vinculada aos objetivos específicos.
    6.  **Metodologia:** Etapas operacionais do projeto.

-----

## 2\. Catálogo Detalhado de Comentários por Seção

### Seção 1: Introdução e Contextualização

  * **Comentário \#1 – Inclusão de Abstract/Resumo Prévia**
    
      * **ID:** `doco.SI0UH36Vn2HdK9ki83d0Ig`
      * **Trecho Selecionado:** Posição imediatamente anterior ao cabeçalho da Seção 1
      * **Conteúdo:** Adicionar um resumo inicial de dois parágrafos em português apresentando contexto, objetivos e achados preliminares.

  * **Comentário \#2 – Estrutura Didática da Introdução**
    
      * **ID:** `doco.n7zP0m_hm51kih4jDX1cZg`
      * **Trecho Selecionado:** `1. Introdução e Contextualização`
      * **Conteúdo:** Apresentar a plataforma gradualmente (o que faz, análises, fluxo de uso, autoria), detalhar a problemáticas do *parsing*, explicitar termos técnicos e incluir elementos essenciais (pergunta de pesquisa, objetivos e organização).

  * **Comentário \#3 – Citação do Site Oficial**
    
      * **ID:** `doco.zFJ0dxiu33Px2c9aKidPTw`
      * **Trecho Selecionado:** `O CorText Manager`
      * **Conteúdo:** Inserir nota de rodapé ou citação direta com o link do site da plataforma.

  * **Comentário \#4 – Caracterização Institucional e Código Aberto**
    
      * **ID:** `doco.xDf08fSPDZKJeACKN0_NQg`
      * **Trecho Selecionado:** ` plataforma digital  `
      * **Conteúdo:** Explicitar quem desenvolveu a ferramenta, em qual país e destacar que ela é fruto de um projeto de pesquisa *open-source*, justificando a motivação científica para o estudo.

  * **Comentário \#5 – Identificação da Equipe/Laboratório**
    
      * **ID:** `doco.riWdQoGk0u2nGHJjjf11OA`
      * **Trecho Selecionado:** ` multidisciplinar  `
      * **Conteúdo:** Especificar o laboratório de pesquisa ao qual a equipe multidisciplinar está vinculada.

  * **Comentário \#6 – Fricção de Dados nas Ciências Sociais**
    
      * **ID:** `doco.cGYkzhL1lJ4Ii1rLyRLr-A`
      * **Trecho Selecionado:** `Para sustentar esse volume massivo de requisições`
      * **Conteúdo:** Adicionar parágrafo anterior contextualizando os tipos e formatos de dados nas ciências sociais para estruturar o problema sob dois eixos: volume e heterogeneidade.

  * **Comentário \#7 – Imprecisão de Linguagem**
    
      * **ID:** `doco.9LW87zShcFTyQcqtpHPGLw`
      * **Trecho Selecionado:** `da melhor forma possível,`
      * **Conteúdo:** Substituir o trecho informal por uma descrição quantitativa e precisa ou removê-lo.

  * **Comentário \#8 – Comprovação Empírica da Fricção**
    
      * **ID:** `doco.7J-j1IvITvJ_8Pk6xInYnQ`
      * **Trecho Selecionado:** `a importação de *corpora* frequentemente representam um ponto de dificuldade e fricção técnica para os pesquisadores.`
      * **Conteúdo:** Sustentar a afirmação utilizando dados estatísticos da auditoria ou relatos diretos de usuários.

  * **Comentário \#9 – Redação dos Objetivos da Pesquisa**
    
      * **ID:** `doco.CDQuexKCmQivs5Gc7wXdbg`
      * **Trecho Selecionado:** `A presente pesquisa propõe o desenvolvimento e a avaliação de`
      * **Conteúdo:** Incluir o termo "concepção" ou "idealização" no escopo das contribuições ("propõe a concepção, o desenvolvimento e a avaliação...").

  * **Comentário \#10 – Definição de Conceito Central**
    
      * **ID:** `doco.BfoBmkOHjykwbB1AxjGbCw`
      * **Trecho Selecionado:** `Observabilidade Sociotécnica`
      * **Conteúdo:** Apresentar a definição formal do termo ao introduzi-lo.

  * **Comentário \#11 – Terminologia do Artefato**
    
      * **ID:** `doco.hANE_f4p8ID9GVdUxalRTQ`
      * **Trecho Selecionado:** `protótipo`
      * **Conteúdo:** Questionamento quanto ao uso da palavra "protótipo" em vez de "software" ou "programa".

  * **Comentário \#12 – Explicitação Prévia dos Conceitos**
    
      * **ID:** `doco.N38uIq1Kz1u3cXsMAN0wNA`
      * **Trecho Selecionado:** `Qualidade de Dados (*Data Profiling*) e Recuperação Aumentada por Geração (RAG)`
      * **Conteúdo:** Inserir um parágrafo ou subseção de revisão teórica definindo os conceitos de *Data Profiling* e *RAG* antes de propor sua aplicação.

  * **Comentário \#13 – Foco Positivo da Proposta**
    
      * **ID:** `doco.jieVhqQVscGf4SNoCfiNgA`
      * **Trecho Selecionado:** `A proposta não visa alterar a arquitetura nativa da plataforma,`
      * **Conteúdo:** Reformular a frase para enunciar primeiramente o que a solução entrega, sem iniciar enfatizando o que ela não altera.

-----

### Seção 2: Evidências e Caracterização do Problema

  * **Comentário \#14 – Detalhes da Amostra Empírica**
    
      * **ID:** `doco.x_4DPR4hN_MgSSjGMAcfCA`
      * **Trecho Selecionado:** `uma auditoria quantitativa no fórum oficial de suporte da comunidade`
      * **Conteúdo:** Destaca a relevância da evidência empírica e solicita especificar o período temporal coberto pela raspagem e o perfil dos participantes do fórum.

  * **Comentário \#15 – Justificativa do Impacto Indireto**
    
      * **ID:** `doco.qFxlxk-YwEGsjbJV0HzpZw`
      * **Trecho Selecionado:** `decorrem exclusivamente de inconsistências ocultas originadas em *Data Parsing*`
      * **Conteúdo:** Apresentar exemplos ou esclarecer a metodologia utilizada para concluir que 38,3% dos tópicos decorrem de erros de parsing.

  * **Comentário \#16 – Referenciação de Terminologia**
    
      * **ID:** `doco.0vyQIq_UT9Hf5XtXAR6KFg`
      * **Trecho Selecionado:** `(Staff as Human Parser)`
      * **Conteúdo:** Fornecer conceituação e referência bibliográfica para o termo "Staff as Human Parser".

  * **Comentário \#17 – Adequação Vocabular Acadêmica**
    
      * **ID:** `doco.bjRUydsH8F2ijlto26Al-w`
      * **Trecho Selecionado:** `engajamento orgânico`
      * **Conteúdo:** Substituir a expressão "engajamento orgânico" (conceito de marketing) por uma formulação técnica focada na contagem de visualizações dos tópicos de suporte.

  * **Comentário \#18 – Padronização de Termos Estrangeiros**
    
      * **ID:** `doco.NHQhzyOe9eiZilljR3G5uA`
      * **Trecho Selecionado:** `Data Profiling`
      * **Conteúdo:** Definir e manter a padronização estilística para termos em inglês (uso de itálico ou notas explicativas).

  * **Comentário \#19 – Suavização do Tom das Afirmações**
    
      * **ID:** `doco.eZ-qQ8t2mKg7EU0mkXXRKg`
      * **Trecho Selecionado:** ` resolverão diretamente  `
      * **Conteúdo:** Substituir o verbo categórico por uma redação condicional/hipotética, uma vez que a eficácia da solução ainda será submetida a teste.

-----

### Seção 3: Trabalhos Relacionados

  * **Comentário \#20 – Reestruturação e Nome da Seção**
      * **ID:** `doco.NrfdVl5Ww-CcqxEl_2pvFQ`
      * **Trecho Selecionado:** `# **3. Trabalhos Relacionados**`
      * **Conteúdo:** Alterar o título para "Fundamentação Teórica e Trabalhos Relacionados". Dividir em subseções conceituais (3.1 Qualidade de dados e Data Profiling; 3.2 RAG e LLMs no suporte técnico; 3.3 Observabilidade e STS; 3.4 Síntese e lacuna) e adicionar análise comparativa com soluções existentes.

-----

### Seção 4: Pergunta de Pesquisa

  * **Comentário \#21 – Articulação com a Fundamentação**
      * **ID:** `doco.3RJyzU-l8kkcOme7I5zjmg`
      * **Trecho Selecionado:** `# **4. Pergunta de Pesquisa**`
      * **Conteúdo:** Apresentar a pergunta de forma sintética na Introdução e desdobrá-la nesta seção, conectando seus componentes às subseções teóricas apresentadas anteriormente.

-----

### Seção 5: Objetivos

  * **Comentário \#22 – Verbo de Ação do Objetivo Geral**
    
      * **ID:** `doco.LsiS1BA9ShGy-rwD1xUlQw`
      * **Trecho Selecionado:** `Desenvolver, documentar`
      * **Conteúdo:** Ajustar a redação para "Conceitualizar, desenvolver, documentar e avaliar...".

  * **Comentário \#23 – Denominação do Artefato**
    
      * **ID:** `doco.ll3Gz0-oIXvOEF-lEHQQxg`
      * **Trecho Selecionado:** `protótipo`
      * **Conteúdo:** Reiteração para evitar a palavra "protótipo" a fim de valorizar o escopo do artefato.

  * **Comentário \#24 – Correção Técnica do Conceito de Teste**
    
      * **ID:** `doco.D_lY6RCHfSSKHj3Mi1Xpyw`
      * **Trecho Selecionado:** `Assistente de fEngenharia do Caos`
      * **Conteúdo:** Corrigir "Engenharia do Caos" para "Injeção de Falhas", pois a Engenharia do Caos foca em resiliência de sistemas em produção, enquanto o projeto realiza testes com arquivos de entrada corrompidos.

  * **Comentário \#25 – Padronização de Itálico**
    
      * **ID:** `doco.nZAGM0p6DG6sNipxpLYqkw`
      * **Trecho Selecionado:** `Data Parsing`
      * **Conteúdo:** Garantir a padronização estilística de termos em inglês em itálico.

-----