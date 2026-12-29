# Coordenação e retomada com ou sem outras conversas

Uma única conversa basta para coordenar. Registre o essencial na [memória local](memoria.md) quando a gravação estiver autorizada. O histórico de um aplicativo pode complementar esse registro. Não dependa de acesso a conversas anteriores.

## Primeiro, delimite o pedido

1. Distinga consulta, plano, produção, continuidade, revisão, recuperação e mudança das próprias instruções. Uma consulta fica em leitura. Um pedido de plano termina no plano. Se a produção estiver pausada, preserve a pausa. Para pedido incoerente ou ambíguo, consulte a [Orientação do pedido](pedido.md).
2. Confira curso, oferta, turma, etapa quando houver, UC, aula, encontros e versão da FO. Procure o vínculo no histórico da turma e confirme a origem antes de criar uma nova versão. Quando faltar o plano, solicite o anexo da FO. Se houver títulos semelhantes, verifique o conteúdo e a versão. Uma mesma aula pode ocupar vários encontros.
3. Confira a última situação comprovada, a tarefa em andamento e quem está editando. Evite duas pessoas alterando a mesma versão. Sem passagem de responsabilidade clara, confira o estado em leitura. Se uma operação for interrompida, procure o resultado antes de repeti-la.
4. Antes de criar ou converter slides, inclusive em piloto, confira se o instrutor escolheu o formato para esse pedido ou definiu sua preferência como padrão. Caso falte essa informação, pergunte “Você prefere Slidev ou PowerPoint? Recomendo Slidev para animações, especialmente para controlar e repetir cada etapa.” Aguarde a escolha para criar a apresentação. Respeite o formato já pedido. Uma revisão do arquivo existente preserva seu formato, salvo solicitação de mudança.
5. Se uma adaptação eliminar uma ação prática, explique ao instrutor o que deixa de ser observado e quais evidências continuam possíveis. Aguarde autorização específica antes da substituição. A autorização, o planejamento e o ensaio não demonstram aprendizagem.

## Papéis e limites de revisão

- A coordenação delimita a rodada, identifica relações úteis entre UCs e acompanha versões. Use os [modelos](modelos.md) para registrar a meta por aula. O mesmo responsável pode organizar etapas sucessivas no próprio chat.
- A autoria cuida apenas da aula atribuída. Uma correção retoma a mesma aula. Mantenha uma única versão em edição por vez para aquela aula. Preserve a versão aprovada.
- A continuidade em leitura resume histórico, fonte, limites e próximo passo, sem produzir outra aula. Uma mudança de conversa preserva o papel e o escopo.
- A revisão relata achados sem editar. Quando possível, encaminhe a dois revisores independentes da autoria e entre si, um pedagógico e técnico e outro visual e funcional. Iniciem pela projeção e pela atividade do estudante. Confrontem depois o resultado com a FO. Devolvam os achados à autoria e reavaliem a versão corrigida.
- Sem revisores independentes, faça duas autoavaliações separadas e identifique-as como tais. Preserve como pendentes as verificações de independência e os demais testes não realizados. Entregue a prévia com seus limites, sem declarar aceite integral. Uma nova conversa da mesma autoria, por si só, não comprova independência.

Só compartilhe arquivos ou acione outras conversas com autorização adequada e acesso permitido. Restrinja o material ao necessário para a tarefa. Sem esse acesso, execute as etapas locais possíveis e ofereça um resumo para retomada. Nunca presuma envio, aprovação ou publicação.

## Auxiliar opcional de decisão

[decidir.py](../scripts/decidir.py) sugere o próximo passo após a interpretação do pedido. Não interpreta linguagem natural, acessa o banco, cria conversas nem envia dados. Sem Python, siga o fluxo acima. Com Python 3, execute da pasta da skill `python -B scripts/decidir.py "../trabalho/pedido.json"`. Também aceita JSON em UTF-8 pela entrada padrão. Use um pedido por aula. Exemplo fictício de retomada em uma única conversa.

```json
{
  "papel": "coordenador",
  "intencao": "continuar",
  "curso": "Gestão",
  "oferta": "Noturna",
  "turma": "Grupo B",
  "uc": "Comunicação profissional",
  "aula": 3,
  "estado": "produzida",
  "versao": "v2",
  "fo_disponivel": true,
  "fonte_conferida": true,
  "busca_concluida": true,
  "reserva_conferida": true,
  "evidencia": false,
  "meio_confirmado": true,
  "chats": []
}
```

O resultado `retomar_registro` aponta para a versão v2. A observação `verificar_repertorio` lembra que produção de material e aprendizagem são situações distintas.

- Papéis aceitos em `papel` são `coordenador`, `autor`, `revisor` e `continuidade`. Em `intencao` use `consultar`, `planejar`, `preparar`, `continuar`, `revisar`, `recuperar` ou `revisar_instrucoes`.
- Em `estado` use `nova` para uma aula ainda sem registro ou informe a situação da versão localizada, como `planejada`, `produzida`, `aprovada`, `ministrada`, `demonstrada` ou `recuperacao`. Forneça o identificador de `versao` como texto. Diferencie evidência de aprendizagem, ausência de registro e dificuldade documentada.
- Nos demais indicadores use `true` ou `false`. Informe `fo_disponivel` após a busca. Marque `fonte_conferida` depois de conferir FO, contexto curricular, horário e continuidade aplicáveis. Use `data_ambigua` para uma ocorrência por resolver.
- Use `somente_leitura` ou `producao_pausada` quando aplicável. Sinalize `troca_coordenador` e só confirme `transferencia_confirmada` após a passagem de responsabilidade. Use `em_edicao`, `reserva_de_terceiro` ou `conflito` para impedir concorrência.
- Marque `busca_concluida` depois da consulta ao histórico disponível e `reserva_conferida` após verificar se há edição concorrente. Em `chats`, informe apenas identificadores confirmados de conversas equivalentes. Use lista vazia na operação local sem outras conversas.
- Para criar ou converter slides, marque `criar_apresentacao` e inclua `formato` como texto só quando escolhido pelo instrutor. Use `expansao_autorizada` apenas para uma aula completa autorizada.
- Em recuperação, use `orientacao_imediata` para apoio no chat e `prerequisito_pendente` se houver dificuldade constatada. Informe `requer_pratica` ou `requer_digital` quando a execução for necessária. Sinalize `substitui_pratica` antes de mudar a atividade. Só marque `substituicao_autorizada` se houver decisão expressa e específica do instrutor.
