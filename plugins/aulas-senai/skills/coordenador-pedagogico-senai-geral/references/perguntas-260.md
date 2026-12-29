# Conferência das 260 perguntas

Use em produção e revisão de apresentações de qualquer curso, inclusive pilotos. Em simples consulta, responda em leitura. Leia em ordem e associe as respostas à [matriz de nove critérios](matriz-de-aceite.md) e à [condução da aula](aula.md). As perguntas avaliam o trabalho de quem prepara a aula. Não as envie ao instrutor como formulário de entrada.

## Como registrar

Autoria, coordenação e revisores percorrem os itens de 1 a 260. Cada papel responde com base no próprio exame e indica o que depende de outra avaliação. A coordenação compara os pareceres e consolida uma linha por pergunta, aula, UC e versão. Registre o item, a evidência localizável e o responsável pelo parecer, por função ou identificador local. Nos itens 79 a 90 verifique cada passagem, nos 91 a 128 cada explicação e nos 129 a 151 cada controle e estado pertinente. Referencie as ocorrências detalhadas na matriz. A contagem de arquivos ou de telas jamais basta.

| Estado | Quando usar |
|---|---|
| A | Condição atendida, com evidência. Em perguntas sobre riscos, como 13, 83, 88, 111 e 206, mostre como verificou e evitou o problema. |
| C | Há falha identificada. Aponte o impacto, corrija na origem e teste novamente. |
| P | Falta evidência, acesso, revisão, competência para julgar ou tempo para verificar. |
| NA | O item está fora do escopo por motivo demonstrável. Escreva a razão específica. |

Percorra inclusive os itens que não se aplicam. Por exemplo, uma aula de argumentação sem cálculo pode justificar NA para substituição de valores em fórmulas. Em atividade exclusivamente oral ou digital sem impresso previsto, justifique NA apenas para as verificações específicas do impresso. Quando o impresso fizer parte da entrega, um teste de impressão ainda não feito fica P. Para revisão em uma só conversa, siga [os papéis e seus limites](chats.md). Sem revisões independentes, preserve as pendências correspondentes. A falta de um recurso não significa que o requisito deixou de existir.

Mantenha as evidências de ensaio separadas do que ocorreu em aula. Uma alternativa autorizada pode comprovar apenas parte da capacidade. Ao revisar um piloto, identifique o trecho testado. Uma linha trocada, omitida, repetida, C ou P impede declarar aceite integral. Reavalie as ocorrências afetadas depois de cada correção. A decisão do instrutor e a autorização de publicação são próprias.

## Verificação estrutural opcional

O [auxiliar local](../scripts/conferir_260.py) funciona com Python 3 e a biblioteca padrão. Execute da pasta da skill, ajustando os caminhos para arquivos privados de trabalho **fora da pasta da skill**. Identifique a oferta, a turma, a UC e a aula no primeiro argumento após o modo. Use como segundo argumento a apresentação ou um arquivo ZIP da versão completa quando houver mídias externas ou um PDF associado.

```text
python -B scripts/conferir_260.py criar "Curso A | Turma B | Comunicação | Aula 1" "../trabalho/aula.zip" "../trabalho/revisao.csv"
python -B scripts/conferir_260.py verificar "Curso A | Turma B | Comunicação | Aula 1" "../trabalho/aula.zip" "../trabalho/revisao.csv"
```

Entre os comandos, abra o CSV em UTF-8 com separador de ponto e vírgula e colunas de texto. Preencha somente `estado`, `evidencia` e `responsavel`. Use uma justificativa específica por item, de pelo menos 12 caracteres. O primeiro comando cria as linhas pendentes sem sobrescrever um registro existente. O segundo compara a identificação, o resumo SHA-256 do arquivo, a ordem, os enunciados e os campos obrigatórios. Qualquer alteração no material pede um novo registro de versão e uma análise de impacto, preservando o anterior. O teste estrutural não emite parecer pedagógico.

Sem Python, use uma tabela local com as mesmas sete colunas, substituindo o resumo do arquivo por uma identificação verificável da versão caso necessário. Sem permissão de gravação, forneça a tabela para o instrutor guardar. Se necessário, trabalhe em lotes consecutivos e mantenha o último item conferido e as pendências até completar as 260 linhas.

```text
uc;versao;id;pergunta;estado;evidencia;responsavel
```

**Localização.** 1–35 plano, continuidade e abertura. 36–78 raciocínio e matemática. 79–128 passagens e representação. 129–180 funcionamento, linguagem e docência. 181–240 tarefa, correção, tempo e estudo. 241–260 verificação final.

## 1. Alinhamento com o plano de curso

1. A aula corresponde ao curso, à turma, à etapa, à UC e ao encontro corretos?
2. Consultei a FO vigente e as orientações curriculares e metodológicas aplicáveis à oferta?
3. Todas as capacidades previstas para esse encontro foram contempladas?
4. Todos os conhecimentos previstos foram desenvolvidos?
5. Respeitei integralmente o verbo de cada capacidade?
6. Cada capacidade possui uma atividade que permite avaliá-la?
7. Consigo identificar exatamente onde cada conhecimento foi ensinado e avaliado?
8. A evidência produzida pelo estudante permite comprovar a capacidade exigida?
9. Os conteúdos e procedimentos estão tecnicamente corretos e atualizados?
10. Os recursos necessários estão disponíveis para essa turma no ambiente da aula?

## 2. Conhecimentos anteriores e continuidade

11. Consultei o histórico das aulas anteriores dessa turma?
12. Diferenciei o conteúdo planejado, produzido, ministrado e efetivamente aprendido?
13. Estou presumindo algum conhecimento que ainda não foi ensinado?
14. Quando não existe evidência de aprendizagem, preparei uma verificação inicial?
15. O estudante que faltou à aula anterior consegue acompanhar a explicação?
16. Consultei as demais UCs pertinentes da mesma oferta para identificar conhecimentos relacionados?
17. A ligação com outra UC realmente ajuda a compreender o assunto atual?
18. Expliquei de onde veio essa informação e por que estamos retomando-a?
19. Respeitei a ordem cronológica das disciplinas?
20. Preparei uma continuidade coerente para a próxima aula?

## 3. Introdução da aula

21. A primeira tela apresenta o nome completo da UC, sua sigla quando houver, a identificação da aula e o tema?
22. Sendo a primeira aula, expliquei o que essa disciplina estuda?
23. Expliquei para que ela serve na formação profissional?
24. Apresentei uma dificuldade real que essa área ajuda a resolver?
25. O aluno consegue compreender por que precisa aprender esse conteúdo?
26. Expliquei o que aprenderemos hoje?
27. Expliquei como aprenderemos e até onde chegaremos?
28. Apresentei uma visão geral do percurso da aula?
29. Reservei espaço suficiente para explicar cada parte da introdução?
30. Apresentei o tópico **“Capacidades que serão avaliadas”** antes da situação-problema?
31. Apresentei integralmente cada capacidade?
32. Traduzi cada capacidade para uma ação que o estudante consiga compreender?
33. Expliquei como será reconhecido um bom desempenho?
34. Diferenciei o que será ensinado, avaliado e aprofundado posteriormente?
35. Somente depois dessas explicações apresentei a situação-problema?

## 4. Contextualização e construção do raciocínio

36. Quem apresenta o problema?
37. O que essa pessoa precisa conseguir?
38. Qual dificuldade está enfrentando?
39. Por que essa dificuldade merece investigação?
40. Quais informações já possuímos?
41. Quais informações ainda precisamos descobrir?
42. Diferenciei fatos, relatos, hipóteses e conclusões?
43. Evitei apresentar uma solução antes de investigar o problema?
44. Cada pergunta possui uma razão compreensível para ser feita?
45. Expliquei por que precisaríamos de cada fonte, ferramenta, observação, imagem ou cálculo?
46. Expliquei o que podemos concluir a partir de cada informação?
47. Expliquei também o que ainda não podemos concluir?
48. O resultado de cada investigação cria naturalmente a necessidade do próximo conhecimento?

## 5. Explicação de cada conceito novo

49. O que é?
50. Para que serve?
51. Onde é utilizado?
52. Como funciona?
53. Como reconhecê-lo em uma situação, imagem ou registro?
54. Quais são suas partes relevantes?
55. Qual é a função de cada parte?
56. Qual detalhe o estudante precisa observar?
57. Por que esse conceito apareceu neste momento da aula?
58. Como ele se relaciona com o problema apresentado?
59. Como utilizá-lo ou aplicá-lo?
60. Quais são suas limitações?
61. Existe algum conhecimento anterior necessário para compreendê-lo?
62. Esse conhecimento anterior já foi explicado?
63. Apresentei um exemplo concreto?
64. Demonstrei o procedimento antes de solicitar sua execução?
65. Expliquei as siglas e os termos técnicos antes de exigir seu uso?

## 6. Matemática, fórmulas e cálculos

66. Expliquei o que a grandeza ou o indicador representa na situação antes de apresentar a fórmula?
67. Expliquei o significado de cada símbolo?
68. Expliquei as unidades de medida utilizadas?
69. Desenvolvi os conhecimentos matemáticos necessários?
70. Expliquei por que determinada operação matemática será utilizada?
71. Mostrei de onde veio cada valor?
72. Demonstrei a substituição dos valores na fórmula?
73. Apresentei as operações intermediárias sem saltar etapas?
74. Demonstrei visualmente as conversões de unidades?
75. Expliquei o significado do resultado encontrado?
76. Verifiquei se o resultado faz sentido na situação apresentada?
77. Expliquei os erros mais prováveis e como identificá-los?
78. Apresentei outro exemplo para o estudante tentar sozinho?

## 7. Interligação entre slides

79. O que o estudante acabou de aprender?
80. Qual dúvida permaneceu após a explicação anterior?
81. Por que precisamos entrar no assunto seguinte?
82. O slide atual responde a uma necessidade criada anteriormente?
83. Existe alguma mudança brusca de assunto?
84. Introduzi algum objeto, exemplo ou situação sem explicar sua origem?
85. Ao mudar de objeto, expliquei o que mudou e o que permaneceu igual?
86. O estudante consegue compreender a ligação entre os dois slides?
87. Se eu retirar a expressão “agora vamos”, a ligação entre os assuntos continua fazendo sentido?
88. Se eu trocar o nome do objeto, recurso ou processo por outro, a justificativa continuaria igual e genérica?
89. O encerramento deste slide prepara naturalmente o próximo?
90. A última tela responde ao objetivo apresentado no início da aula?

## 8. Representação visual e animações

91. O que está escrito pode ser demonstrado visualmente?
92. Existe uma representação adequada para essa explicação?
93. A animação apresenta o conjunto ou a situação antes de detalhar suas partes?
94. O estudante consegue localizar a parte, o dado ou a etapa em destaque?
95. A animação demonstra a função desse elemento no conjunto?
96. Demonstra o mecanismo, a regra ou a sequência de decisões que explica o resultado?
97. Demonstra a causa da mudança?
98. Demonstra a própria mudança?
99. Demonstra a consequência?
100. Permite identificar o que permaneceu igual?
101. Cada afirmação relevante possui correspondência visual?
102. O destaque acontece no momento correto da explicação?
103. O movimento direciona a atenção para o detalhe que está sendo explicado?
104. A aproximação permite enxergar o detalhe necessário?
105. Uma vista interna, um corte, uma comparação de registros ou um detalhamento por etapas ajudaria na compreensão?
106. A perspectiva escolhida permite entender o funcionamento?
107. Os elementos mantêm identidade, proporção, posição, sentido e cores coerentes entre as cenas?
108. Existe continuidade visual ao mudar de slide?
109. O movimento respeita o comportamento real do objeto ou do processo representado?
110. Os elementos que dependem uns dos outros estão sincronizados?
111. A animação poderia produzir uma interpretação tecnicamente incorreta?
112. Existe algum movimento decorativo que prejudique a compreensão?
113. A animação demonstra algo que o texto afirma sem evidências?
114. Está clara a diferença entre ilustração, simulação, hipótese e dado observado ou medido?
115. Quando uma representação permanecer estática, existe justificativa pedagógica?
116. As fontes e os direitos de utilização dos recursos visuais foram verificados?

## 9. Teste inverso da animação

117. Se eu esconder o texto explicativo e observar somente a animação, mantendo as identificações essenciais, consigo descrever o que está acontecendo?
118. Consigo identificar quem ou o que está realizando a ação?
119. Consigo perceber por que essa ação aconteceu?
120. Consigo identificar o resultado dessa ação?
121. Consigo perceber o que aconteceu antes, durante e depois?
122. O estudante poderia confundir dois elementos?
123. Poderia interpretar uma mudança de unidade ou representação como uma mudança na situação real?
124. Poderia interpretar uma hipótese como um fato ocorrido?
125. Ao retornar ao texto, encontro alguma afirmação que a animação deixou de demonstrar?
126. Existe algum detalhe que somente um profissional experiente conseguiria perceber?
127. O aluno conseguiria prever o próximo acontecimento utilizando o que acabou de observar?
128. Conseguiria aplicar o mesmo raciocínio em uma situação diferente?

## 10. Qualidade visual e funcionamento

129. O padrão visual aplicável à oferta do SENAI foi respeitado com os recursos de uso autorizado?
130. Os textos possuem tamanho adequado para leitura no fundo da sala?
131. O contraste permite distinguir todas as informações?
132. Existe excesso de texto em alguma tela?
133. Existem palavras cortadas, sobreposições ou informações escondidas?
134. Os elementos importantes continuam legíveis durante o movimento?
135. As transições são naturais e fluidas?
136. Existem intervalos ociosos ou movimentos desnecessariamente lentos?
137. A velocidade permite acompanhar o que está acontecendo?
138. A animação pode ser pausada exatamente no momento necessário?
139. A retomada acontece sem saltos?
140. A repetição funciona corretamente?
141. O professor consegue retornar às etapas anteriores?
142. É possível retornar à visão geral da situação ou do objeto?
143. Todos os comandos funcionam com teclado e mouse?
144. A navegação continua funcionando após clicar em um elemento interativo?
145. As teclas Tab, Esc, Page Up e Page Down foram verificadas?
146. Os controles interferem na visualização do conteúdo?
147. Existe uma alternativa legível para movimento reduzido?
148. A apresentação foi testada em 1024×768, 1280×720, 1366×768 e 1920×1080?
149. A fluidez foi observada durante a execução real?
150. A apresentação funciona sem internet e sem dependências externas?
151. A apresentação continua funcionando quando aberta em outra pasta?

## 11. Linguagem e didática para o público da turma

152. A linguagem é compreensível para a faixa etária, o repertório e o nível de formação da turma?
153. A explicação parece uma aula conduzida por um professor?
154. Existem frases genéricas ou artificiais características de textos produzidos por IA?
155. Existem explicações circulares que repetem a própria definição?
156. Existem informações implícitas que deveriam estar explícitas?
157. Estou utilizando conhecimentos profissionais que o aluno ainda não possui?
158. Os exemplos são próximos de situações que a turma consegue compreender?
159. As analogias ajudam a compreender o conceito?
160. Expliquei onde termina a validade de cada analogia?
161. O estudante consegue acompanhar a leitura sem precisar consultar outro material?
162. As perguntas permitem raciocinar com o conhecimento já apresentado?
163. Existe tempo suficiente para pensar antes da resposta?
164. Considerei diferentes níveis de conhecimento e dificuldades de aprendizagem?
165. Considerei formas diferentes de raciocinar e demonstrar a aprendizagem?

## 12. Autonomia do professor

166. Consigo abrir a apresentação e ministrar a aula inteira sem estudar um roteiro separado?
167. Todas as explicações essenciais estão disponíveis na projeção?
168. Sei exatamente o que explicar em cada imagem ou animação?
169. Sei por que estou apresentando aquele conteúdo?
170. Sei qual pergunta fazer aos estudantes?
171. Sei qual resposta ou raciocínio esperar?
172. Consigo explicar uma resposta incorreta?
173. Sei quando aguardar a participação dos estudantes?
174. Sei quando solicitar que observem, respondam ou copiem?
175. Está indicado exatamente o trecho que deverá ser copiado?
176. Consigo orientar a atividade utilizando somente a apresentação e o PDF?
177. Consigo corrigir todas as questões sem consultar outro arquivo?
178. Consigo conduzir naturalmente a transição para o assunto seguinte?
179. Existe alguma informação necessária escondida exclusivamente nas notas do apresentador?
180. Consigo concluir a aula retomando o objetivo inicial?

## 13. Atividade e situação de aprendizagem

181. A atividade apresenta uma situação de aprendizagem contextualizada?
182. O estudante entende qual problema deverá resolver?
183. Entende por que realizará essa atividade?
184. Entende o que precisa descobrir?
185. Entende como deverá realizar a investigação?
186. Sabe quais materiais utilizar?
187. Sabe se trabalhará individualmente, em dupla ou em grupo?
188. Sabe quanto tempo possui?
189. Sabe exatamente o que deverá entregar?
190. Sabe quais critérios serão utilizados na avaliação?
191. Existe um exemplo resolvido antes da atividade?
192. O enunciado completo da atividade está concentrado em uma única tela de orientação?
193. Com essa tela parada, o aluno consegue explicar o primeiro passo?
194. Existe somente um PDF contendo a atividade completa daquela aula e UC?
195. O PDF identifica a atividade e reserva campos para a identificação do estudante e a data, conforme as orientações da turma?
196. Apresenta todos os dados, imagens, tabelas e informações necessários?
197. O aluno consegue resolver a atividade utilizando somente o PDF após a explicação?
198. Existe espaço suficiente para escrever, calcular e desenhar?
199. A impressão em preto e branco permanece compreensível?
200. A quantidade de folhas foi reduzida sem comprometer a atividade?
201. Foram evitados recortes e preparações desnecessárias?
202. A atividade preserva a capacidade exigida pela FO?
203. Caso uma prática tenha sido substituída, houve consulta e autorização expressa do instrutor para essa mudança?
204. Há uma forma de recolher evidência individual do desempenho de cada estudante e, se a atividade já ocorreu, foi possível obtê-la?

## 14. Correção e recuperação da aprendizagem

205. O aluno consegue realizar sua tentativa antes de visualizar a resposta?
206. A própria animação revela antecipadamente alguma resposta?
207. A correção segue a ordem das questões?
208. O enunciado e os dados necessários são retomados durante a correção?
209. Cada resposta possui uma justificativa compreensível?
210. Cada cálculo apresenta seu desenvolvimento completo?
211. As correções também possuem representações visuais e animações quando necessárias?
212. As questões abertas apresentam exemplos de respostas aceitáveis?
213. Estão explicados os critérios para considerar uma resposta correta?
214. Foram identificados os erros mais prováveis?
215. Foi explicado por que esses erros acontecem?
216. Foi demonstrado como corrigi-los?
217. Existe uma nova oportunidade para o aluno demonstrar que compreendeu?
218. A tentativa original do estudante é preservada?
219. Existe uma estratégia de recuperação para as dificuldades previstas?

## 15. Tempo e viabilidade da aula

220. A aula cabe no horário real da turma?
221. Os intervalos foram descontados corretamente?
222. Considerei o tempo de explicação?
223. Considerei o tempo de leitura dos estudantes?
224. Considerei o tempo de cópia de um estudante mais lento?
225. Considerei perguntas, dúvidas e participação?
226. Considerei a distribuição e o recolhimento das atividades?
227. Considerei a organização dos grupos e os rodízios?
228. Reservei tempo suficiente para a tentativa individual?
229. Reservei tempo suficiente para a correção?
230. Existe uma margem para imprevistos?
231. A atividade é viável para a quantidade real de estudantes?
232. Existe alternativa compatível com os recursos disponíveis caso algum equipamento falhe?

## 16. Encerramento e material para estudo

233. A aula respondeu ao problema inicial?
234. O estudante consegue explicar o que aprendeu?
235. Consegue identificar onde utilizará esse conhecimento?
236. Existe uma síntese final que permita estudar posteriormente?
237. O registro contém conceitos, exemplos e, quando necessários, procedimentos, fórmulas e unidades suficientes?
238. O aluno conseguiria reconstruir o raciocínio estudando somente seu registro?
239. Foi apresentado o que permanece em aberto?
240. Existe uma ligação natural com o próximo encontro ou com outra UC, quando pertinente?

## 17. Revisão independente e aceite final

241. O autor revisou integralmente a própria produção?
242. Um revisor independente realizou a revisão pedagógica e técnica?
243. Outro revisor independente realizou a revisão visual e funcional?
244. Os revisores começaram pela projeção sem consultar notas ou gabaritos?
245. Cada revisor resolveu a atividade antes de consultar a correção?
246. O coordenador percorreu pessoalmente a apresentação inteira como estudante iniciante?
247. O coordenador repetiu o percurso como professor?
248. Cada slide foi analisado individualmente?
249. Cada etapa significativa de cada animação foi analisada individualmente?
250. Foram verificadas as transições entre todas as cenas?
251. Cada problema encontrado possui evidência, impacto e correção registrada?
252. Foram procurados problemas semelhantes no restante da apresentação?
253. As correções foram novamente testadas?
254. Os revisores independentes reavaliaram as alterações?
255. A versão entregue corresponde exatamente à versão testada?
256. As fontes editáveis e os projetos de animação podem ser reabertos?
257. O histórico da UC foi atualizado?
258. Foram diferenciados os estados produzido, aprovado, ministrado e aprendizagem demonstrada?
259. Todas as limitações reais foram comunicadas?
260. A apresentação pode ser entregue ao professor sem nenhuma pendência de verificação que comprometa sua utilização?
