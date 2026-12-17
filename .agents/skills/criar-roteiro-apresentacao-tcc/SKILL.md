---
name: criar-roteiro-apresentacao-tcc
description: "Criar roteiro completo para apresentação de TCC/monografia em formato de aula/defesa (tipo PowerPoint/Gamma/Canva), slide a slide. Use SEMPRE que o usuário pedir para apresentar um TCC, montar slides, criar uma aula explicando cada capítulo/seção, um roteiro de fala para banca, um prompt detalhado para IA gerar slides, ou falar de apresentação em PowerPoint, defesa, seminário, aula inaugural ou exposição acadêmica — mesmo que ele não mencione a palavra 'skill' e mesmo que o arquivo-fonte seja LaTeX, Markdown, PDF ou Word. Cobre conceitos, referências, ligação teoria–trabalho, figuras reais do trabalho, cores, imagens de fundo, animações e estado atual honesto (concluído × pendente)."
---

# Criar roteiro de apresentação de TCC (aula/defesa)

Gere um roteiro executável por outro IA/humano em PowerPoint, Gamma, Canva ou
Google Slides. O arquivo final é Markdown, slide a slide, com texto de tela,
fala do apresentador, visual, cores, imagem, animação e referência.

## 1. Ler as fontes ANTES de escrever (nunca de memória)

Leia integralmente, nesta ordem:

1. `metadata.yaml` (ou folha de rosto do PDF/LaTeX): título, subtítulo, autor,
   instituição, programa, orientador(a), ano/local, resumo, palavras-chave.
2. Cada capítulo/seção do trabalho: `content/*.md` em ordem alfabética,
   `main.tex`, ou o PDF, conforme o repositório. Anote para cada seção:
   ideia central, conceito-chave, referência que a sustenta, número/evidência.
3. `references.bib` (ou lista de referências): monte o mapa conceito→autor/ano.
   Só cite autores que estão na bibliografia real do trabalho.
4. `images/` e `assets/`: liste os arquivos reais. Para cada figura útil anote
   o caminho exato, o que ela mostra e em qual capítulo é usada. Nunca
   presuma que uma imagem "provavelmente existe".
5. `git log --oneline -5` e `git status --short`: inferir versão/estado atual.
6. Notas de elaboração no texto (`[Nota de elaboração ...]`, `placeholder`,
   "a preencher"): são a fonte primária do que AINDA NÃO está pronto.

## 2. Fidelidade — regra de ouro

- **Nunca invente resultado, número, citação ou tela.** Se H1/H2, testes,
  questionário ou capturas reais ainda são protocolo/placeholder no TCC,
  escreva no roteiro: `⧗ PENDENTE — preencher com o valor real antes de
  apresentar` e indique onde o dado deve sair (tabela/seção do TCC).
- Distinga em todo slide de estado: ✅ concluído · 🔄 em execução ·
  ⏳ planejado/protocolo · 🖼 placeholder (imagem provisória).
- Se a numeração de figuras/tabelas do texto divergir do nome do arquivo
  (ex.: `figura2_*.png` chamada de "Figura 6" no corpo), cite SEMPRE o
  caminho do arquivo e avise a IA de slides para renumerar na ordem da aula.
- Nomes de banca/examinadores em `[Nome ...]` no trabalho: mantenha o
  marcador e liste no checklist final; nunca invente nomes.

## 3. Decidir o formato da aula (presumir, declarar, permitir troca)

Quando o usuário não especificar duração/público, presuma e DECLAIRE na
capa do roteiro:

- Formato padrão: **aula de defesa — versão completa ≈ 40–50 min**
  (36–42 slides principais + backup), com variante defensável de
  **20 min** (só slides marcados ★) mapeada no início.
- Público presumido: banca + colegas/pós-graduandos não especialistas no
  tema específico, mas com formação em computação/SI.
- Ritmo: 1 slide ≈ 60–90 s de fala. Slides de divisão de capítulo = respiro.

Marque no inventário de slides quais são ★ (versão curta) e quais são de
backup/perguntas da banca (apêndice), para o apresentador nunca se perder.

## 4. Estrutura obrigatória do roteiro

Use exatamente esta ordem no `.md` gerado:

1. **Como usar este roteiro** — para quem é, duração, como colar o prompt na
   IA de slides, aviso de fidelidade (Seção 2).
2. **Mapa do TCC** — tabelinha capítulo → seção → ideia em 1 frase.
3. **Design system global** — paleta (hex), tipografia, tamanho/formato
   (16:9), margens, rodapé, acessibilidade (contraste, fonte ≥ 24 pt no
   corpo, daltonismo), e o que NÃO fazer.
4. **Inventário de imagens reais** — tabela arquivo → slide → uso →
   situação (final/provisória/placeholder) + prompts de imagem de fundo
   gerativa para os slides sem figura do trabalho.
5. **Slide a slide** — um bloco por slide, seguindo o template da Seção 5.
6. **Slides de backup (apêndice)** — glossário/siglas, referências por eixo,
   cronograma/estado atual, perguntas prováveis da banca com resposta curta,
   checklist pré-apresentação (o que fechar antes do dia).
7. **Prompt-mestre** — um bloco de texto pronto para colar na IA geradora de
   slides (PowerPoint/Copilot, Gamma, Canva), resumindo design + estrutura.
8. **Roteiro de fala corrida** (opcional, se o tempo permitir) — a fala dos
   slides principais em texto corrido, para treino/ensaio e teleprompter.

Ordem didática dos slides principais (adapte capítulos ao TCC real):

capa → pergunta-gancho/epígrafe → mapa/roteiro da aula → 1 slide de síntese
por capítulo (na ordem do trabalho) → problema/pergunta → conceitos →
evidências/resultados → arquitetura/solução → validação → conclusões →
trabalhos futuros → encerramento/perguntas. Divisores entre capítulos.

## 5. Template de cada slide (copiar para todos)

```markdown
### Slide N — Título curto em linguagem de aula ★(opcional)
- **Objetivo didático (1 frase):** o público sai sabendo o quê?
- **Texto na tela (máx. 5 bullets, ≤ 20 palavras cada):**
  - ...
- **Fala do apresentador (≈60–90 s):** roteiro literal, abertura com analogia
  ou pergunta, fechamento ligando ao próximo slide.
- **Conceito explicado de forma simples:** definição em 1 frase + analogia
  cotidiana entre parênteses (ex.: caixa-preta = micro-ondas sem timer).
- **Referência (rodapé do slide):** Autor (ano) — só da bibliografia real.
  Formato curto: (LATOUR, 1987).
- **Ligação com o trabalho:** Cap. X, Seção Y, Tabela/Figura Z, caminho
  `images/arquivo.png` se houver.
- **Visual / imagem de fundo:** descrição, prompt pronto p/ gerar imagem,
  ou "usar figura real do TCC".
- **Cores/animação:** cor de destaque do slide; animação (Fade, Morph,
  Fly-In por bullet) e transição; o que NÃO animar.
- **Interação (quando couber):** pergunta de 10 s à plateia / "se lembrarem…".
- **Erro comum a evitar:** o que a IA de slides tende a fazer de errado aqui.
```

## 6. Design e acessibilidade (padrões a aplicar em todo roteiro)

- 16:9, fundo claro `#F7F9FC`, texto principal `#0B2C4A`, destaques por
  função (primário `#0B2C4A`, apoio `#0E7C7B`, alerta `#E9A426`,
  erro/perigo `#B42318`, neutro `#5A6B7C`) — sempre com hex no roteiro.
- Fonte sem serifa legível: Montserrat/Inter (títulos) + Inter/Calibri
  (corpo); corpo ≥ 24 pt, título ≥ 32 pt, rodapé de referência ≥ 14 pt.
- Nunca texto sobre foto sem véu/overlay escuro ≥ 60%; nunca documento
  inteiro colado no slide; 1 ideia por slide.
- Semáforo de cores (verde/amarelo/vermelho) só quando o próprio trabalho
  usa semáforo — e explique a legenda na fala.
- Logotipo institucional só em capa e encerramento, sem distorcer.

## 7. Verificação antes de entregar

- [ ] Li todos os capítulos e a bibliografia; cada slide conceitual tem
      referência real do `.bib`.
- [ ] Cada número citado (%, N, p, mediana) conferido no texto-fonte.
- [ ] Toda imagem citada existe em `images/` com o caminho exato.
- [ ] Pendências marcadas ⧗, sem resultado inventado.
- [ ] Template da Seção 5 aplicado em TODOS os slides, sem exceção.
- [ ] Duração total estimada e marcação ★ soma ≈ duração declarada.
- [ ] Checklist final lista placeholders a fechar antes da sessão.

## 8. Entrega

Salve como `apresentacao/roteiro-apresentacao-tcc.md` na raiz do trabalho
(salvo pedido contrário). Resuma ao usuário: nº de slides, duração estimada,
quais pendências ⧗ precisam de dado real, e onde o arquivo foi salvo.
Não gere o `.pptx` salvo pedido explícito — o produto desta skill é o roteiro.
