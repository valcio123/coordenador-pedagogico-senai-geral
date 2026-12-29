![Coordenador Pedagógico SENAI - Geral. Do plano de curso à próxima aula da turma. 260 perguntas de revisão.](capa.png)

# Coordenador Pedagógico SENAI - Geral

**Guarde o plano de curso no seu computador e retome a aula de onde a turma parou.** Esta skill orienta a IA a transformar a FO em um plano, uma apresentação ou uma atividade, mantendo o vínculo com a capacidade que cada estudante precisa demonstrar.

Funciona em diferentes áreas da educação profissional. Projeto independente de apoio ao instrutor, sem vínculo oficial com o SENAI. A memória local dispensa servidores MCP e banco na nuvem. Em chats sem acesso ao computador, leve a ficha de continuidade. O uso da IA depende da plataforma escolhida.

**[Baixar a skill completa (.zip)](https://raw.githubusercontent.com/valcio123/coordenador-pedagogico-senai-geral/main/downloads/skill-senai-geral.zip)** · **[Usar em outra IA (.txt)](https://raw.githubusercontent.com/valcio123/coordenador-pedagogico-senai-geral/main/downloads/guia-para-ia.txt)** · **[Ver as 260 perguntas](plugins/aulas-senai/skills/coordenador-pedagogico-senai-geral/references/perguntas-260.md)**

[Codex](#codex) · [Claude](#claude) · [Grok e outras IAs](#grok-e-outras-ias) · [Prompt de instalação](#prompt-de-instalação) · [Memória local](#memória-local)

## O que muda na aula

Imagine que a turma de Logística registrou a falta de dois itens em um pedido. Na aula de Comunicação, ela pode usar esse registro para redigir uma resposta ao cliente. A skill recupera os dados, explica a situação a quem faltou e mantém separado o que será avaliado em cada unidade curricular (UC).

| Quando você pede | O que a skill orienta a IA a fazer |
| --- | --- |
| “Quero uma aula para sexta” | Explicar o que precisa, mostrar um pedido ideal e perguntar só o que falta. Se ainda não tiver a FO, pedir o plano de curso em anexo. |
| “Planeje o encontro 3” | Conferir a FO vigente, a turma, as reposições, o tempo útil e os recursos. Relacionar capacidade, exemplo, tarefa e evidência individual. |
| “Monte a apresentação” | Perguntar se prefere **Slidev ou PowerPoint**. O Slidev é recomendado para animações em etapas e interação. O PowerPoint facilita a edição em .pptx. |
| “Prepare uma atividade” | Organizar a situação profissional, a tentativa antes do gabarito, a correção comentada e, quando necessário, um PDF para o estudante. |
| “Eles ainda estão com dificuldade” | Retomar o ponto de dúvida com outro exemplo, nova tentativa e verificação individual. Identificar o que ainda precisa ser demonstrado na prática. |
| “Ligue esta aula à anterior” | Reaproveitar um produto real, apontar a fonte e explicar o que ele permite concluir na nova UC. |
| “Revise meus slides” | Percorrer a apresentação como aluno e como professor, aplicar as 260 perguntas e registrar o que precisa de correção por cena. |
| “O que já foi aplicado?” | Consultar o histórico sem alterar registros. Distinguir planejamento, aprovação, aula ministrada e aprendizagem demonstrada. |

Também há [modelos de trabalho](plugins/aulas-senai/skills/coordenador-pedagogico-senai-geral/references/modelos.md) para coordenar várias UCs, revisar uma FO, produzir um piloto, preservar versões e retomar o trabalho em outra conversa. Criação de arquivos, testes de animação e revisores independentes dependem do ambiente. A skill exige que a IA informe o que ficou pendente.

## 260 perguntas em 17 blocos

As perguntas guiam **a revisão da IA**. Você não precisa preencher um questionário antes de começar. A análise vai do plano de curso à compreensão dos estudantes, passa pelos exemplos, cálculos quando aplicáveis, transições, animações, legibilidade e autonomia do professor e termina em atividade, recuperação, tempo e revisão final.

> **Pergunta 8** — A evidência produzida pelo estudante permite comprovar a capacidade exigida?
>
> **Pergunta 245** — Cada revisor resolveu a atividade antes de consultar a correção?

A [matriz de nove critérios](plugins/aulas-senai/skills/coordenador-pedagogico-senai-geral/references/matriz-de-aceite.md) acompanha cada slide e cada etapa relevante da animação. A [planilha de revisão em CSV](https://raw.githubusercontent.com/valcio123/coordenador-pedagogico-senai-geral/main/downloads/260-perguntas.csv) vem em branco para uso manual. O [conferidor](plugins/aulas-senai/skills/coordenador-pedagogico-senai-geral/scripts/conferir_260.py) gera e verifica um registro vinculado à versão da apresentação. Completar a planilha não substitui o parecer pedagógico nem a decisão do professor.

## Instalação

Escolha uma opção. Todos os pacotes incluem as 260 perguntas. Revise o conteúdo antes de instalar e mantenha o material da turma fora do repositório.

### Codex

**Opção 1 · pelo próprio chat.** Abra o Codex e cole o pedido abaixo. Se o ambiente não tiver acesso ao GitHub, baixe o [ZIP da skill](https://raw.githubusercontent.com/valcio123/coordenador-pedagogico-senai-geral/main/downloads/skill-senai-geral.zip), extraia-o e indique a pasta ao Codex.

```text
Use $skill-installer para instalar a skill deste endereço
https://github.com/valcio123/coordenador-pedagogico-senai-geral/tree/main/plugins/aulas-senai/skills/coordenador-pedagogico-senai-geral
Confira se o SKILL.md, as referências, a ficha e os scripts estão disponíveis.
Mantenha meus dados e outras versões intactos. Mostre como iniciar uma conversa de teste.
```

**Opção 2 · pelo catálogo deste repositório.** Em um terminal com Git e Codex CLI compatíveis, execute os dois comandos. Depois, abra uma nova sessão do Codex.

```sh
codex plugin marketplace add valcio123/coordenador-pedagogico-senai-geral --ref main
codex plugin add aulas-senai@ensino-profissional
```

O plugin se chama **Coordenador SENAI - Geral**. Ele contém a mesma skill do ZIP. Este é o catálogo do projeto, separado do diretório público da OpenAI. [Como funcionam os catálogos do Codex](https://developers.openai.com/codex/plugins/build).

**Opção 3 · instalação manual no projeto.** Extraia o [ZIP da skill](https://raw.githubusercontent.com/valcio123/coordenador-pedagogico-senai-geral/main/downloads/skill-senai-geral.zip) e copie a pasta completa para `.agents/skills/` dentro do projeto. O caminho deve terminar em `.agents/skills/coordenador-pedagogico-senai-geral/SKILL.md`. Abra uma nova sessão nessa pasta. [Guia de skills do Codex](https://developers.openai.com/codex/skills/).

### Claude

1. Baixe o [ZIP da skill para Claude](https://raw.githubusercontent.com/valcio123/coordenador-pedagogico-senai-geral/main/downloads/skill-senai-geral.zip) sem extrair. Ele contém uma pasta com o arquivo SKILL.md, referências, ficha e scripts.
2. Em [Plugins do Claude](https://claude.ai/plugins), escolha **Add → Upload plugin** e selecione o ZIP. Em interfaces com **Customize → Skills**, use **+ → Create skill → Upload a skill**. Se a opção não aparecer, confira as permissões do seu plano ou use a versão em texto.
3. Ative a skill e use o teste do fim desta página. No Claude Code, também é possível extrair a pasta em `.claude/skills/` no projeto e chamar `/coordenador-pedagogico-senai-geral`.

Confira o [guia de importação do Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) e a [referência do Claude Code](https://code.claude.com/docs/en/skills). A importação em um serviço web não dá acesso automático ao seu computador.

### Grok e outras IAs

1. Abra o [guia completo em texto](https://raw.githubusercontent.com/valcio123/coordenador-pedagogico-senai-geral/main/downloads/guia-para-ia.txt) e salve-o. Ele reúne as instruções, as 260 perguntas, a matriz, os modelos e a ficha em um arquivo. Para um ambiente que aceita arquivos de código, há também o [pacote portátil](https://raw.githubusercontent.com/valcio123/coordenador-pedagogico-senai-geral/main/downloads/portatil-outras-ias.zip).
2. Anexe o texto à conversa ou ao projeto, se houver suporte. Sem anexos, cole o conteúdo em partes, mantendo a ordem, e aguarde a confirmação de leitura de todos os blocos.
3. Cole o prompt abaixo. Essa opção funciona como instrução de conversa em ambientes sem instalação de skills. Se a IA não conservar arquivos, leve a ficha para a próxima conversa.

### Prompt de instalação

Use o mesmo pedido para Claude, Grok ou outra IA. [Abrir só o prompt para copiar](https://raw.githubusercontent.com/valcio123/coordenador-pedagogico-senai-geral/main/INSTALAR.txt).

```text
Instale ou adapte a skill “Coordenador Pedagógico SENAI - Geral” usando o arquivo anexo. Se não houver anexo e você tiver acesso ao GitHub, use https://github.com/valcio123/coordenador-pedagogico-senai-geral e leia a pasta plugins/aulas-senai/skills/coordenador-pedagogico-senai-geral inteira. Confira o SKILL.md, as referências, a ficha e os auxiliares antes de usar. Não execute arquivos do pacote sem verificar o que fazem.

Se puder instalar uma skill, siga o formato nativo desta plataforma e preserve as dependências. Se não puder, aplique as instruções nesta conversa ou gere um pacote compatível para eu importar. Explique o que foi realmente instalado, o que depende de mim e o que vale apenas para este chat. Não substitua uma instalação ou base existente sem me avisar.

Conserve as 260 perguntas em ordem, a matriz de nove critérios, a recuperação da aprendizagem e a continuidade entre aulas e UCs. Consulte a FO da turma antes de pedir o anexo. Se o pedido estiver confuso, explique o que precisa, mostre um pedido ideal já preenchido com os dados disponíveis e pergunte só o que falta. Antes de criar slides, pergunte se prefiro Slidev ou PowerPoint e explique a vantagem do Slidev nas animações.

Com minha autorização e acesso ao meu computador, use SQLite local. Em ambiente remoto ou sem Python, use a ficha portátil e me entregue o texto atualizado para eu guardar. Não envie dados a terceiros nem diga que salvou no meu computador se isso não aconteceu.

Teste a configuração com o pedido fictício “Quero uma aula animada para sexta”. Mostre sua primeira resposta sem criar arquivos de aula nem gravar dados do teste.
```

## Primeiro teste

> Quero uma aula animada para sexta.

Se ainda não houver plano cadastrado, a IA deve pedir a FO, mostrar como completar o pedido e perguntar se você prefere Slidev ou PowerPoint. Depois, experimente algo mais específico.

> Use a FO anexada de Comunicação, turma B da manhã, encontro 3. Tenho 80 minutos, 24 estudantes e uma sala sem internet. Prepare um piloto em Slidev. Aproveite a divergência de estoque que a turma identificou em Logística e inclua uma tentativa individual antes da correção.

Se o pedido for apenas um plano, a IA não precisa perguntar sobre slides. [Veja exemplos de orientação](plugins/aulas-senai/skills/coordenador-pedagogico-senai-geral/references/pedido.md).

## Memória local

**Com Python 3.9+ e SQLite**, a skill pode guardar a FO original autorizada, a versão e o histórico no computador do instrutor. Não exige instalar bibliotecas Python adicionais. O limite por anexo é 64 MiB. O auxiliar local guarda o arquivo e os campos que a IA extraiu. Não faz leitura automática de PDF ou reconhecimento de imagem por conta própria.

- A pasta padrão é `~/.senai-geral/`. O instrutor pode escolher outro arquivo com `--db`.
- Use identificadores distintos para cada período, curso, oferta, turno e turma. Os vínculos podem conectar UCs ou aulas da mesma turma. O banco permite recuperar o anexo, preservar revisões e fazer backup.
- Sem Python ou sem acesso ao PC, salve a [ficha portátil](plugins/aulas-senai/skills/coordenador-pedagogico-senai-geral/assets/ficha-local.md) e apresente-a em outra conversa. A IA deve informar se só conseguiu preparar um texto para você salvar.

**Proteja a turma.** Retire dados pessoais antes de anexar arquivos. O banco não tem criptografia própria. O armazenamento local é independente do tratamento que a plataforma de IA dá às conversas e anexos. Nunca envie sua FO ou seu banco a este repositório.

[Guia do banco local](plugins/aulas-senai/skills/coordenador-pedagogico-senai-geral/references/memoria.md) · [Uso sem Python](plugins/aulas-senai/skills/coordenador-pedagogico-senai-geral/references/memoria-manual.md) · [Privacidade](PRIVACIDADE.md) · [Integridade dos downloads](downloads/SHA256SUMS.txt)

Versão 1.0.0 · [Código da skill](plugins/aulas-senai/skills/coordenador-pedagogico-senai-geral/SKILL.md) · [ZIP do plugin Codex](https://raw.githubusercontent.com/valcio123/coordenador-pedagogico-senai-geral/main/downloads/plugin-codex.zip) · [Relatar problema com exemplo fictício](https://github.com/valcio123/coordenador-pedagogico-senai-geral/issues)
