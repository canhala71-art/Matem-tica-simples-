"""Nível 2 — Módulo 6: Inequações (aulas 22–27)."""
from n2h import *
SUB = 'inequacoes'
R = range(-300, 301)
def ints(p): return [x for x in R if p(x)]
def mx(p): return max(ints(p))
def mn(p): return min(ints(p))
def cnt(p): return len(ints(p))
def eq(got, exp): assert got == exp, (got, exp); return exp

# ---------- I1: conceito e princípios ----------
C = 'inequacoes.principios'; ex = []
ex += [num(1, C, "Qual é o menor inteiro que satisfaz $x+3>7$?", eq(mn(lambda x: x+3 > 7), 5), "x + 3 > 7 → x > 4; o menor inteiro é 5.", ["Subtrai 3 aos dois membros."]),
       num(1, C, "Qual é o maior inteiro que satisfaz $x-2<5$?", eq(mx(lambda x: x-2 < 5), 6), "x − 2 < 5 → x < 7; o maior inteiro é 6.", ["Soma 2 aos dois membros."]),
       tf(1, C, "Somar o mesmo número aos dois membros de uma desigualdade mantém o sentido.", True, "Somar ou subtrair o mesmo número nunca altera o sentido.", ["Princípio aditivo."])]
ex += [num(2, C, "Qual é o maior inteiro que satisfaz $2x<9$?", eq(mx(lambda x: 2*x < 9), 4), "x < 4,5; o maior inteiro é 4.", ["Divide por 2 (positivo)."]),
       num(2, C, "Qual é o menor inteiro que satisfaz $3x\\ge10$?", eq(mn(lambda x: 3*x >= 10), 4), "x ≥ 10/3 ≈ 3,33; o menor inteiro é 4.", ["Divide por 3."]),
       num(2, C, "Qual é o maior inteiro que satisfaz $-2x>6$?", eq(mx(lambda x: -2*x > 6), -4), "Dividir por −2 inverte o sentido: x < −3; o maior inteiro é −4.", ["Divisão por número negativo inverte."]),
       num(2, C, "Qual é o menor inteiro que satisfaz $-x\\le5$?", eq(mn(lambda x: -x <= 5), -5), "Multiplicar por −1 inverte: x ≥ −5.", ["Multiplica por −1."])]
ex += [num(3, C, "Quantos inteiros satisfazem $-3<x\\le4$?", eq(cnt(lambda x: -3 < x <= 4), 7), "Os inteiros são −2, −1, 0, 1, 2, 3, 4.", ["Exclui −3, inclui 4."]),
       num(3, C, "Qual é o maior inteiro que satisfaz $-4x+1>13$?", eq(mx(lambda x: -4*x+1 > 13), -4), "−4x > 12 → x < −3 (inverteu); maior inteiro −4.", ["Subtrai 1; depois divide por −4."]),
       mc(3, C, "Resolver $-5x<20$ dá:", ["$x>-4$", "$x<-4$", "$x>4$", "$x<4$"], 0, "Divide por −5 e inverte o sentido: x > −4.", ["Número negativo inverte."]),
       tf(2, C, "Se $a<b$ então $-a<-b$.", False, "Multiplicar por −1 inverte o sentido: −a > −b. Exemplo: 2 < 5 mas −2 > −5.", ["Testa com 2 e 5."])]
A = std(SUB, 'Inequações — princípios', 'inequacoes-principios', 'Desigualdades e princípios de equivalência', 'inequacoes-principios-equivalencia',
 'Aprende o que é uma inequação e a regra que inverte o sentido da desigualdade.', 30,
 'distinguir equação de inequação, aplicar os princípios aditivo e multiplicativo e saber quando o sentido se inverte.', 'equações do 1.º grau, números inteiros e a recta numérica.',
 'Um táxi só pode gastar até 1 500 Kz: aqui não há um valor exato, há **muitos valores possíveis**. É isso que uma inequação descreve.',
 "Uma **inequação** compara duas expressões com $<$, $\\le$, $>$ ou $\\ge$. A sua solução é, em geral, **um conjunto de valores**, não um só.\n\n**Princípio aditivo:** somar ou subtrair o mesmo número aos dois membros **mantém** o sentido. De $x+3>7$ obtém-se $x>4$.\n\n**Princípio multiplicativo:** multiplicar ou dividir os dois membros por um número **positivo** mantém o sentido; por um número **negativo** **inverte-o**.\n\nPorquê? Com $2<5$, multiplicar por $-1$ dá $-2$ e $-5$, e $-2>-5$. Os números ficaram em ordem contrária na recta.\n\nExemplo: $-2x>6$. Divide por $-2$ e inverte: $x<-3$.\n\n**Verificação:** escolhe um número da solução (por exemplo $-4$) e substitui: $-2\\cdot(-4)=8>6$ ✓. Escolhe outro de fora (por exemplo $0$): $0>6$ é falso ✓.\n\n**Casos especiais:** quando se chega a algo sempre verdadeiro ($1>0$) a solução são **todos** os números; quando se chega a algo falso ($1<0$) **não há solução**.\n\n**Erros comuns:** não inverter o sentido ao dividir por negativo; trocar $<$ por $\\le$; tratar a inequação como equação e dar um só valor.",
 'Uma **inequação** é uma desigualdade com incógnita. Duas inequações são **equivalentes** se têm o mesmo conjunto-solução.',
 '$$a<b\\Rightarrow a+c<b+c\\qquad a<b,\\ c>0\\Rightarrow ac<bc\\qquad a<b,\\ c<0\\Rightarrow ac>bc$$',
 ['$x+3>7\\Rightarrow x>4$.', '$2x<9\\Rightarrow x<4{,}5$ (dividir por 2, positivo).', '$-2x>6\\Rightarrow x<-3$ (dividir por $-2$ inverte).',
  '$-x\\le5\\Rightarrow x\\ge-5$.', '$-4x+1>13\\Rightarrow-4x>12\\Rightarrow x<-3$.', '$x+1>x$ é verdadeira para todo o $x$: solução $\\mathbb{R}$.'],
 "Resolve connosco: **$-3x+2\\le11$.**\n\n1) Subtrai 2: $-3x\\le9$.\n\n2) Divide por $-3$ **e inverte**: $x\\ge-3$.\n\n3) Verifica com $x=0$: $2\\le11$ ✓; com $x=-5$: $17\\le11$ é falso ✓.",
 '**Desafio.** Explica com números porque é que $-3<2$ mas $-3\\cdot(-1)>2\\cdot(-1)$. Depois resolve $-6x>-24$.',
 ['distinguir equação e inequação', 'aplicar o princípio aditivo', 'aplicar o multiplicativo e inverter quando preciso', 'verificar uma solução com um valor de teste', 'reconhecer impossíveis e sempre verdadeiras'], ex)
write(2, 22, A)

# ---------- I2: 1.º grau ----------
C = 'inequacoes.primeiro_grau'; ex = []
ex += [num(1, C, "Qual é o menor inteiro que satisfaz $5x>20$?", eq(mn(lambda x: 5*x > 20), 5), "x > 4 → 5.", ["Divide por 5."]),
       num(1, C, "Qual é o maior inteiro que satisfaz $x+8\\le15$?", eq(mx(lambda x: x+8 <= 15), 7), "x ≤ 7.", ["Subtrai 8."]),
       num(1, C, "Qual é o maior inteiro que satisfaz $2x-1<7$?", eq(mx(lambda x: 2*x-1 < 7), 3), "2x < 8 → x < 4 → 3.", ["Soma 1; divide por 2."])]
ex += [num(2, C, "Qual é o menor inteiro que satisfaz $3x+2\\ge14$?", eq(mn(lambda x: 3*x+2 >= 14), 4), "3x ≥ 12 → x ≥ 4.", ["Subtrai 2."]),
       num(2, C, "Qual é o maior inteiro que satisfaz $5-2x>1$?", eq(mx(lambda x: 5-2*x > 1), 1), "−2x > −4 → x < 2 → 1.", ["Inverte ao dividir por −2."]),
       num(2, C, "Qual é o maior inteiro que satisfaz $4x-3<2x+9$?", eq(mx(lambda x: 4*x-3 < 2*x+9), 5), "2x < 12 → x < 6 → 5.", ["Passa x para a esquerda."]),
       num(2, C, "Qual é o maior inteiro que satisfaz $2(x-3)\\le x+4$?", eq(mx(lambda x: 2*(x-3) <= x+4), 10), "2x − 6 ≤ x + 4 → x ≤ 10.", ["Distributiva primeiro."])]
ex += [num(3, C, "Qual é o maior inteiro que satisfaz $\\dfrac{x}{2}+\\dfrac{x}{3}<5$?", 5, "5x/6 < 5 → x < 6 → 5.", ["Denominador comum 6."]),
       num(3, C, "Qual é o maior inteiro que satisfaz $\\dfrac{x-1}{3}\\ge\\dfrac{x+1}{2}$?", -5, "2(x−1) ≥ 3(x+1) → 2x − 2 ≥ 3x + 3 → x ≤ −5.", ["Multiplica por 6 (positivo)."]),
       num(3, C, "Qual é o menor inteiro que satisfaz $3(2x-1)-2(x+4)>1$?", eq(mn(lambda x: 3*(2*x-1)-2*(x+4) > 1), 4), "6x − 3 − 2x − 8 > 1 → 4x > 12 → x > 3.", ["Distributiva; reduz."]),
       mc(3, C, "A inequação $2x+1>2x+3$:", ["não tem solução", "é verdadeira para todo o x", "tem solução x > 1", "tem solução x < 1"], 0, "Cancelando 2x fica 1 > 3, falso: conjunto vazio.", ["Cancela 2x."])]
assert all(not (2*x+1 > 2*x+3) for x in R)
assert all((x/2 + x/3 < 5) == (x < 6) for x in R) and all(((x-1)/3 >= (x+1)/2) == (x <= -5) for x in R)
A = std(SUB, 'Inequações do 1.º grau', 'inequacoes-1-grau', 'Inequações do 1.º grau: parênteses, frações e dois membros', 'inequacoes-1-grau-resolucao',
 'Resolve inequações do 1.º grau com parênteses, frações e incógnita nos dois membros.', 35,
 'resolver inequações do 1.º grau seguindo uma ordem fixa de passos e escrever o conjunto-solução.', 'princípios de equivalência das inequações e resolução de equações do 1.º grau.',
 'Resolver uma inequação é como resolver uma equação, com **um cuidado extra**: o sentido da desigualdade.',
 "**Método em 5 passos:**\n\n1) **Elimina denominadores** multiplicando pelo m.m.c. (positivo, não inverte).\n\n2) **Elimina parênteses** (propriedade distributiva).\n\n3) **Separa** os termos com $x$ de um lado e os números do outro (mudando o sinal ao trocar de lado).\n\n4) **Reduz** termos semelhantes: $ax<b$.\n\n5) **Divide por $a$** — se $a<0$, **inverte o sentido**.\n\nExemplo: $4x-3<2x+9$. Passa $2x$: $2x-3<9$. Passa $-3$: $2x<12$. Divide: $x<6$.\n\nExemplo com parênteses: $2(x-3)\\le x+4\\Rightarrow2x-6\\le x+4\\Rightarrow x\\le10$.\n\nExemplo com frações: $\\frac{x}{2}+\\frac{x}{3}<5$. Multiplica por 6: $3x+2x<30$, logo $5x<30$, $x<6$.\n\n**Solução em intervalo:** $x<6$ escreve-se $]-\\infty,6[$.\n\n**Casos especiais:** se desaparecer $x$ e ficar algo falso (como $1>3$), não há solução; se ficar verdadeiro, todo o número serve.\n\n**Verificação:** testa um valor dentro e outro fora do conjunto-solução.\n\n**Erros comuns:** multiplicar só um termo pelo m.m.c.; esquecer de inverter com $a<0$; errar o sinal ao mudar de membro.",
 'Uma inequação do 1.º grau reduz-se a $ax<b$ (ou $\\le,>,\\ge$) com $a\\ne0$.',
 '$$ax<b\\Rightarrow\\begin{cases}x<\\frac{b}{a}&a>0\\\\ x>\\frac{b}{a}&a<0\\end{cases}$$',
 ['$3x+2\\ge14\\Rightarrow x\\ge4$.', '$5-2x>1\\Rightarrow-2x>-4\\Rightarrow x<2$.', '$4x-3<2x+9\\Rightarrow x<6$.', '$2(x-3)\\le x+4\\Rightarrow x\\le10$.',
  '$\\frac{x-1}{3}\\ge\\frac{x+1}{2}\\Rightarrow2x-2\\ge3x+3\\Rightarrow x\\le-5$.', '$2x+1>2x+3$ dá $1>3$: sem solução.'],
 "Resolve connosco: **$\\dfrac{x+1}{2}-\\dfrac{x}{3}>1$.**\n\n1) Multiplica por 6: $3(x+1)-2x>6$.\n\n2) Distributiva: $3x+3-2x>6$.\n\n3) Reduz: $x+3>6$, logo $x>3$.\n\n4) Verifica com $x=4$: $2{,}5-1{,}33>1$ ✓.",
 '**Desafio.** Resolve $\\dfrac{2-x}{4}<\\dfrac{x}{2}-1$ e escreve a solução em forma de intervalo.',
 ['eliminar denominadores', 'eliminar parênteses', 'isolar x', 'inverter o sentido quando divide por negativo', 'detetar impossíveis e sempre verdadeiras'], ex)
write(2, 23, A)

# ---------- I3: intervalos ----------
C = 'inequacoes.intervalos'; ex = []
ex += [num(1, C, "Quantos inteiros pertencem ao intervalo $[2,7]$?", eq(cnt(lambda x: 2 <= x <= 7), 6), "2, 3, 4, 5, 6, 7.", ["Extremos incluídos."]),
       num(1, C, "Quantos inteiros pertencem ao intervalo $]1,5[$?", eq(cnt(lambda x: 1 < x < 5), 3), "2, 3, 4.", ["Extremos excluídos."]),
       num(1, C, "Qual é o menor inteiro de $]-3,2]$?", eq(mn(lambda x: -3 < x <= 2), -2), "−3 está excluído, logo −2.", ["Parêntese reto virado para fora exclui."])]
ex += [num(2, C, "Quantos inteiros pertencem a $[-3,2[$?", eq(cnt(lambda x: -3 <= x < 2), 5), "−3, −2, −1, 0, 1.", ["Inclui −3; exclui 2."]),
       num(2, C, "Sejam $A=[1,8]$ e $B=]4,12[$. Quantos inteiros tem $A\\cap B$?", eq(cnt(lambda x: 1 <= x <= 8 and 4 < x < 12), 4), "A∩B = ]4,8] → 5, 6, 7, 8.", ["Intersecção: em ambos."]),
       num(2, C, "Sejam $A=[1,4]$ e $B=[3,9]$. Quantos inteiros tem $A\\cup B$?", eq(cnt(lambda x: 1 <= x <= 4 or 3 <= x <= 9), 9), "A∪B = [1,9]: 9 inteiros.", ["União: em pelo menos um."]),
       num(2, C, "Quantos inteiros tem $]-\\infty,3[\\,\\cap\\,[-2,+\\infty[$?", eq(cnt(lambda x: x < 3 and x >= -2), 5), "[−2,3[ → −2, −1, 0, 1, 2.", ["Intersecção dá [−2,3[."]) ]
ex += [num(3, C, "Sejam $A=]-1,5]$ e $B=[2,9[$. Quantos inteiros pertencem a $A$ mas não a $B$?", eq(cnt(lambda x: -1 < x <= 5 and not (2 <= x < 9)), 2), "A tem 0..5; B tem 2..8; fica 0 e 1.", ["Diferença A \\ B."]),
       num(3, C, "Qual é o menor inteiro de $]-\\infty,2]\\cap[-1,+\\infty[$?", eq(mn(lambda x: x <= 2 and x >= -1), -1), "A intersecção é [−1,2]; menor inteiro −1.", ["Intersecção."]),
       mc(3, C, "O conjunto $\\{x: x>3\\ \\text{ou}\\ x\\le-1\\}$ escreve-se:", ["$]-\\infty,-1]\\cup]3,+\\infty[$", "$]-\\infty,-1]\\cap]3,+\\infty[$", "$[-1,3]$", "$]-1,3[$"], 0, "‘ou’ corresponde a união; nenhum número é simultaneamente > 3 e ≤ −1.", ["ou = união."]),
       tf(2, C, "O intervalo $[2,5]$ contém o número 5.", True, "O parêntese reto fechado inclui o extremo.", ["Reto para dentro inclui."])]
A = std(SUB, 'Intervalos', 'inequacoes-intervalos', 'Intervalos reais, recta numérica, união e intersecção', 'inequacoes-intervalos-uniao-interseccao',
 'Escreve soluções como intervalos e opera com união e intersecção.', 30,
 'representar conjuntos na recta, escrever intervalos limitados e ilimitados e calcular uniões e intersecções.', 'inequações do 1.º grau e recta numérica.',
 'A solução de uma inequação raramente é um número. Os **intervalos** são a linguagem para a escrever de forma curta e exata.',
 "**Intervalos limitados** (extremos $a<b$):\n\n$$\\begin{array}{lll}[a,b]&a\\le x\\le b&\\text{fechado}\\\\ ]a,b[&a<x<b&\\text{aberto}\\\\ [a,b[&a\\le x<b&\\text{semiaberto}\\\\ ]a,b]&a<x\\le b&\\text{semiaberto}\\end{array}$$\n\nParêntese reto **para dentro** (ou fechado) **inclui** o extremo; **para fora** (ou aberto) **exclui**.\n\n**Intervalos ilimitados:** $]a,+\\infty[$ é $x>a$; $]-\\infty,b]$ é $x\\le b$. O infinito nunca é incluído.\n\n**Na recta numérica:** bolinha cheia = incluído; bolinha vazia = excluído.\n\n**Intersecção** $A\\cap B$: números que estão em **ambos**. Exemplo: $[1,8]\\cap]4,12[=]4,8]$.\n\n**União** $A\\cup B$: números que estão em **pelo menos um**. Exemplo: $[1,4]\\cup[3,9]=[1,9]$.\n\n**Diferença** $A\\setminus B$: estão em $A$ mas não em $B$.\n\n**Dica:** desenha os dois conjuntos em rectas paralelas e olha para o que fica sobreposto (intersecção) ou coberto (união).\n\n**Erros comuns:** incluir o infinito; trocar ‘e’ (intersecção) por ‘ou’ (união); esquecer que o extremo excluído não conta.",
 'Um **intervalo** é um conjunto de números reais entre dois extremos. **$A\\cap B$**: elementos comuns. **$A\\cup B$**: elementos de $A$ ou de $B$.',
 '$$x>a\\leftrightarrow]a,+\\infty[\\qquad x\\le b\\leftrightarrow]-\\infty,b]\\qquad a\\le x<b\\leftrightarrow[a,b[$$',
 ['$[2,7]$ tem os inteiros 2, 3, 4, 5, 6, 7.', '$]1,5[$ tem os inteiros 2, 3, 4.', '$[1,8]\\cap]4,12[=]4,8]$.', '$[1,4]\\cup[3,9]=[1,9]$.',
  '$x>3$ ou $x\\le-1$: $]-\\infty,-1]\\cup]3,+\\infty[$.', '$]-1,5]\\setminus[2,9[=]-1,2[$.'],
 "Resolve connosco: **$A=]-2,4]$ e $B=[1,7[$. Calcula $A\\cap B$ e $A\\cup B$.**\n\n1) Desenha as duas rectas.\n\n2) Em ambos: de 1 (incluído, está em $B$) até 4 (incluído, está em $A$): $A\\cap B=[1,4]$.\n\n3) Cobertos por algum: de $-2$ (excluído) até 7 (excluído): $A\\cup B=]-2,7[$.",
 '**Desafio.** Escreve em forma de intervalos a solução de $x\\le1$ ou $x>5$ e de $x>-2$ e $x<3$. Qual é uma união e qual é uma intersecção?',
 ['ler e escrever intervalos', 'distinguir extremo incluído e excluído', 'representar na recta', 'calcular intersecção', 'calcular união e diferença'], ex)
write(2, 24, A)

# ---------- I4: duplas e sistemas ----------
C = 'inequacoes.sistemas'; ex = []
ex += [num(1, C, "Qual é o menor inteiro que satisfaz $-1<x<4$?", eq(mn(lambda x: -1 < x < 4), 0), "Os inteiros são 0, 1, 2, 3.", ["−1 está excluído."]),
       num(1, C, "Quantos inteiros satisfazem $2\\le x<6$?", eq(cnt(lambda x: 2 <= x < 6), 4), "2, 3, 4, 5.", ["Inclui 2; exclui 6."]),
       num(1, C, "Quantos inteiros satisfazem $x>2$ e $x<5$?", eq(cnt(lambda x: x > 2 and x < 5), 2), "3 e 4.", ["Intersecção."])]
ex += [num(2, C, "Quantos inteiros satisfazem $1<2x+1\\le9$?", eq(cnt(lambda x: 1 < 2*x+1 <= 9), 4), "0 < 2x ≤ 8 → 0 < x ≤ 4: 1, 2, 3, 4.", ["Subtrai 1 aos três membros."]),
       num(2, C, "Quantos inteiros satisfazem o sistema $\\begin{cases}x+2>5\\\\x-1<6\\end{cases}$?", eq(cnt(lambda x: x+2 > 5 and x-1 < 6), 3), "x > 3 e x < 7: 4, 5, 6.", ["Resolve cada uma."]),
       num(2, C, "Quantos inteiros satisfazem $\\begin{cases}2x-1>3\\\\x+4\\le9\\end{cases}$?", eq(cnt(lambda x: 2*x-1 > 3 and x+4 <= 9), 3), "x > 2 e x ≤ 5: 3, 4, 5.", ["Resolve cada uma."]),
       num(2, C, "Quantos inteiros satisfazem $-3\\le2x-1<7$?", eq(cnt(lambda x: -3 <= 2*x-1 < 7), 5), "−2 ≤ 2x < 8 → −1 ≤ x < 4: −1, 0, 1, 2, 3.", ["Soma 1 aos três membros."])]
ex += [num(3, C, "Quantos inteiros satisfazem $\\begin{cases}3x-2>x+4\\\\5-x>-1\\end{cases}$?", eq(cnt(lambda x: 3*x-2 > x+4 and 5-x > -1), 2), "x > 3 e x < 6: 4, 5.", ["2x > 6; −x > −6."]),
       num(3, C, "Qual é a soma dos inteiros que satisfazem $-5<3x+1\\le10$?", eq(sum(ints(lambda x: -5 < 3*x+1 <= 10)), 5), "−6 < 3x ≤ 9 → −2 < x ≤ 3: −1, 0, 1, 2, 3; soma 5.", ["Isola x nos três membros."]),
       tf(2, C, "O sistema $\\begin{cases}x>5\\\\x<2\\end{cases}$ não tem solução.", True, "Nenhum número é maior que 5 e menor que 2 ao mesmo tempo.", ["Intersecção vazia."]),
       mc(3, C, "A solução do sistema $\\begin{cases}x\\ge-2\\\\x<3\\end{cases}$ é:", ["$[-2,3[$", "$]-2,3]$", "$]-2,3[$", "$[-2,3]$"], 0, "Inclui −2, exclui 3.", ["Intersecção dos dois intervalos."])]
A = std(SUB, 'Inequações duplas e sistemas', 'inequacoes-sistemas', 'Inequações duplas e sistemas de inequações', 'inequacoes-duplas-sistemas',
 'Resolve inequações duplas e sistemas de inequações com intervalos.', 30,
 'resolver inequações duplas, resolver sistemas pela intersecção das soluções e reconhecer sistemas impossíveis.', 'inequações do 1.º grau e intervalos.',
 'Quando se exigem **duas condições ao mesmo tempo** (por exemplo, a nota entre 10 e 14), aparecem as inequações duplas e os sistemas.',
 "**Inequação dupla** $a<f(x)\\le b$: aplica a mesma operação aos **três membros**. Exemplo: $1<2x+1\\le9$. Subtrai 1: $0<2x\\le8$. Divide por 2: $0<x\\le4$. Solução $]0,4]$.\n\n**Sistema de inequações:** resolve **cada** inequação e calcula a **intersecção** das soluções (todas têm de ser verdadeiras).\n\nExemplo: $\\begin{cases}x+2>5\\\\x-1<6\\end{cases}$. A primeira dá $x>3$; a segunda $x<7$. Solução $]3,7[$.\n\n**Sistema impossível:** $x>5$ e $x<2$ não têm números em comum; solução $\\emptyset$.\n\n**Atenção ao sinal:** ao dividir **os três membros** por um número negativo, inverte os **dois** sinais de desigualdade e troca a ordem dos extremos. Exemplo: $-6<-2x\\le4\\Rightarrow3>x\\ge-2$, isto é, $-2\\le x<3$.\n\n**Verificação:** testa um número no intervalo-solução em **todas** as condições.\n\n**Erros comuns:** aplicar a operação só ao membro do meio; fazer a união em vez da intersecção; esquecer de inverter.",
 'Um **sistema de inequações** exige que todas as inequações sejam verdadeiras ao mesmo tempo: a solução é a **intersecção** das soluções.',
 '$$S=S_1\\cap S_2\\qquad a<f(x)<b\\iff f(x)>a\\ \\text{e}\\ f(x)<b$$',
 ['$1<2x+1\\le9\\Rightarrow0<x\\le4$.', '$\\begin{cases}x+2>5\\\\x-1<6\\end{cases}\\Rightarrow]3,7[$.', '$-3\\le2x-1<7\\Rightarrow-1\\le x<4$.',
  '$\\begin{cases}3x-2>x+4\\\\5-x>-1\\end{cases}\\Rightarrow x>3\\text{ e }x<6$.', '$\\begin{cases}x>5\\\\x<2\\end{cases}$: impossível.', '$-5<3x+1\\le10\\Rightarrow-2<x\\le3$.'],
 "Resolve connosco: **$\\begin{cases}2x-3\\ge1\\\\x+5<12\\end{cases}$.**\n\n1) Primeira: $2x\\ge4$, $x\\ge2$.\n\n2) Segunda: $x<7$.\n\n3) Intersecção: $[2,7[$.\n\n4) Inteiros: 2, 3, 4, 5, 6.",
 '**Desafio.** O preço $p$ de um produto tem de estar entre 2 000 Kz (inclusive) e 3 500 Kz (exclusive), mas depois de um desconto de 10% (isto é, $0{,}9p$) tem de ser no máximo 2 700 Kz. Escreve o sistema e resolve-o.',
 ['resolver inequação dupla pelos três membros', 'resolver cada inequação de um sistema', 'calcular a intersecção', 'reconhecer sistema impossível', 'escrever a solução em intervalo'], ex)
write(2, 25, A)

# ---------- I5: 2.º grau ----------
C = 'inequacoes.segundo_grau'; ex = []
ex += [num(1, C, "Quantos inteiros satisfazem $x^2-4<0$?", eq(cnt(lambda x: x*x-4 < 0), 3), "−2 < x < 2: −1, 0, 1.", ["Raízes ±2."]),
       num(1, C, "Quantos inteiros satisfazem $x^2\\le9$?", eq(cnt(lambda x: x*x <= 9), 7), "−3 ≤ x ≤ 3: sete inteiros.", ["Raízes ±3."]),
       num(1, C, "Quantos inteiros satisfazem $x(x-3)<0$?", eq(cnt(lambda x: x*(x-3) < 0), 2), "As raízes são 0 e 3; entre elas: 1, 2.", ["Estuda o sinal."])]
ex += [num(2, C, "Quantos inteiros satisfazem $x^2-5x+6\\le0$?", eq(cnt(lambda x: x*x-5*x+6 <= 0), 2), "Raízes 2 e 3; solução [2,3]: 2 e 3.", ["Parábola para cima: ≤ 0 entre as raízes."]),
       num(2, C, "Qual é o menor inteiro positivo que satisfaz $x^2-x-6>0$?", eq(mn(lambda x: x > 0 and x*x-x-6 > 0), 4), "Raízes −2 e 3: x < −2 ou x > 3; positivo: 4.", ["Fora das raízes."]),
       num(2, C, "Quantos inteiros satisfazem $x^2-9x+14<0$?", eq(cnt(lambda x: x*x-9*x+14 < 0), 4), "Raízes 2 e 7: 3, 4, 5, 6.", ["Entre as raízes, aberto."]),
       num(2, C, "Qual é o maior inteiro negativo que satisfaz $x^2+2x-8\\ge0$?", eq(mx(lambda x: x < 0 and x*x+2*x-8 >= 0), -4), "Raízes −4 e 2: x ≤ −4 ou x ≥ 2; maior negativo: −4.", ["Fora das raízes, incluindo-as."])]
ex += [num(3, C, "Quantos inteiros satisfazem $-x^2+4x-3>0$?", eq(cnt(lambda x: -x*x+4*x-3 > 0), 1), "Parábola para baixo; > 0 entre as raízes 1 e 3: só o 2.", ["a < 0: concavidade para baixo."]),
       num(3, C, "Quantos números reais satisfazem $x^2-6x+9\\le0$?", 1, "(x−3)² ≤ 0 só em x = 3.", ["Quadrado perfeito."]),
       num(3, C, "Quantos inteiros satisfazem $2x^2-5x-3<0$?", eq(cnt(lambda x: 2*x*x-5*x-3 < 0), 3), "Raízes −1/2 e 3: 0, 1, 2.", ["Resolvente: Δ = 49."]),
       mc(3, C, "O conjunto-solução de $x^2+4x+5<0$ é:", ["vazio", "todos os reais", "$]-5,1[$", "$]-1,5[$"], 0, "Δ = 16 − 20 < 0 e a > 0: a parábola está sempre acima do eixo; nunca é negativa.", ["Δ < 0."])]
assert all(x*x+4*x+5 > 0 for x in R)
A = std(SUB, 'Inequações do 2.º grau', 'inequacoes-2-grau', 'Inequações do 2.º grau: estudo do sinal', 'inequacoes-2-grau-sinal',
 'Resolve inequações do 2.º grau com as raízes e o sinal da parábola.', 35,
 'determinar as raízes, esboçar a parábola e ler o conjunto-solução de uma inequação do 2.º grau.', 'equações do 2.º grau e intervalos.',
 'A trajetória de uma bola ou a área de um terreno dão expressões do 2.º grau. Saber **onde são positivas ou negativas** resolve muitos problemas.',
 "Para resolver $ax^2+bx+c\\ \\square\\ 0$ (com $\\square$ igual a $<$, $\\le$, $>$ ou $\\ge$):\n\n1) **Passa tudo para um membro** e deixa $0$ do outro lado.\n\n2) **Calcula as raízes** (evidência, diferença de quadrados ou resolvente).\n\n3) **Esboça a parábola:** se $a>0$ abre para cima; se $a<0$, para baixo.\n\n4) **Lê o sinal:**\n- $a>0$: negativa **entre** as raízes e positiva **fora**;\n- $a<0$: positiva **entre** as raízes e negativa **fora**.\n\n5) **Escreve o intervalo** (inclui as raízes só com $\\le$ ou $\\ge$).\n\nExemplo: $x^2-5x+6\\le0$. Raízes 2 e 3; $a>0$; $\\le0$ **entre** as raízes: $[2,3]$.\n\nExemplo: $x^2-x-6>0$. Raízes $-2$ e 3; $>0$ **fora**: $]-\\infty,-2[\\cup]3,+\\infty[$.\n\n**Sem raízes ($\\Delta<0$):** o sinal é sempre o de $a$. Com $a>0$, $x^2+4x+5>0$ para todo o $x$, e $x^2+4x+5<0$ é impossível.\n\n**Raiz dupla ($\\Delta=0$):** $(x-3)^2\\le0$ só em $x=3$.\n\n**Verificação:** testa um número de cada zona.\n\n**Erros comuns:** esquecer a concavidade; confundir ‘entre’ com ‘fora’; incluir as raízes com $<$ ou $>$; dividir por $x$ ou pela expressão.",
 'O **sinal** de $ax^2+bx+c$ depende da concavidade ($a$) e das raízes. As raízes são os pontos onde a parábola corta o eixo dos $x$.',
 '$$a>0:\\ f<0\\text{ entre as raízes}\\qquad a<0:\\ f>0\\text{ entre as raízes}\\qquad\\Delta<0:\\ \\text{sinal de }a$$',
 ['$x^2-4<0$: raízes $\\pm2$; $]-2,2[$.', '$x^2-5x+6\\le0$: $[2,3]$.', '$x^2-x-6>0$: $]-\\infty,-2[\\cup]3,+\\infty[$.', '$x^2-9x+14<0$: raízes 2 e 7; $]2,7[$.',
  '$-x^2+4x-3>0$: raízes 1 e 3; $a<0$: $]1,3[$.', '$x^2+4x+5<0$: $\\Delta<0$: impossível.'],
 "Resolve connosco: **$x^2-2x-8\\le0$.**\n\n1) Raízes: $\\Delta=4+32=36$; $x=\\frac{2\\pm6}{2}$: $4$ e $-2$.\n\n2) $a=1>0$: negativa entre as raízes.\n\n3) Como é $\\le$, incluem-se as raízes: $[-2,4]$.\n\n4) Teste: $x=0$: $-8\\le0$ ✓.",
 '**Desafio.** O lucro de uma banca é $L(x)=-x^2+10x-16$ (milhares de Kz) para $x$ caixas vendidas. Para que valores de $x$ o lucro é positivo?',
 ['passar para a forma geral', 'calcular as raízes', 'esboçar a parábola', 'ler o sinal e escrever o intervalo', 'tratar Δ<0 e raiz dupla'], ex)
write(2, 26, A)

# ---------- I6: problemas ----------
C = 'inequacoes.problemas'; ex = []
ex += [num(1, C, "Tens 5 000 Kz e cada caderno custa 450 Kz. Quantos cadernos podes comprar, no máximo?", eq(mx(lambda x: 450*x <= 5000), 11), "450n ≤ 5000 → n ≤ 11,1; máximo 11.", ["Divide e arredonda para baixo."]),
       num(1, C, "Um táxi cobra 300 Kz de bandeirada mais 150 Kz por km. Com 1 500 Kz, qual é o máximo de km inteiros?", eq(mx(lambda x: 300+150*x <= 1500), 8), "150k ≤ 1200 → k ≤ 8.", ["Desconta a bandeirada."]),
       num(1, C, "Precisas de pelo menos 18 pontos e cada exercício vale 4. Qual é o mínimo de exercícios certos?", eq(mn(lambda x: 4*x >= 18), 5), "4n ≥ 18 → n ≥ 4,5 → 5.", ["Arredonda para cima."])]
ex += [num(2, C, "Um saco de arroz custa 12 500 Kz. Com 80 000 Kz, quantos sacos podes comprar, no máximo?", eq(mx(lambda x: 12500*x <= 80000), 6), "n ≤ 6,4 → 6.", ["Divide por 12 500."]),
       num(2, C, "Um pacote de dados custa 2 000 Kz fixos mais 25 Kz por MB extra. Com 3 500 Kz, quantos MB extra, no máximo?", eq(mx(lambda x: 2000+25*x <= 3500), 60), "25m ≤ 1500 → m ≤ 60.", ["Desconta os 2 000 fixos."]),
       num(2, C, "A conta de água tem 800 Kz fixos mais 120 Kz por m³. Para não passar de 3 000 Kz, qual é o máximo de m³ inteiros?", eq(mx(lambda x: 800+120*x <= 3000), 18), "120v ≤ 2200 → v ≤ 18,3 → 18.", ["Desconta o fixo."]),
       num(2, C, "Tiveste 12 e 15 em dois testes. Que nota mínima inteira precisas no 3.º para a média ser pelo menos 14?", eq(mn(lambda x: (12+15+x)/3 >= 14), 15), "27 + x ≥ 42 → x ≥ 15.", ["Média = soma/3."])]
ex += [num(3, C, "O plano A custa 2 000 Kz + 30 Kz/kWh e o plano B custa 500 Kz + 50 Kz/kWh. A partir de quantos kWh (inteiros) o plano A fica mais barato?", eq(mn(lambda x: 2000+30*x < 500+50*x), 76), "1500 < 20x → x > 75 → 76.", ["Compara A < B."]),
       num(3, C, "Um retângulo tem largura $x$ e comprimento $x+6$, com perímetro no máximo 60 m. Qual é o maior $x$ inteiro?", eq(mx(lambda x: 2*(x+x+6) <= 60), 12), "4x + 12 ≤ 60 → x ≤ 12.", ["Perímetro = 2(l + c)."]),
       num(3, C, "Compras a 800 Kz cada unidade, tens 6 000 Kz de transporte e vendes a 1 100 Kz. Quantas unidades, no mínimo, para teres lucro?", eq(mn(lambda x: 1100*x > 800*x+6000), 21), "300x > 6000 → x > 20 → 21.", ["Receita > custo."]),
       mc(3, C, "‘A turma tem no máximo 35 alunos’ escreve-se:", ["$n\\le35$", "$n<35$", "$n\\ge35$", "$n>35$"], 0, "‘No máximo’ inclui o próprio valor: n ≤ 35.", ["Máximo = ≤."])]
A = std(SUB, 'Problemas com inequações', 'inequacoes-problemas', 'Problemas de Angola com inequações', 'inequacoes-problemas-angola',
 'Traduz situações reais (Kz, táxi, água, energia) para inequações e resolve-as.', 35,
 'traduzir linguagem corrente para inequações, resolver e interpretar o resultado no contexto, arredondando corretamente.', 'inequações do 1.º e do 2.º grau.',
 'No mercado, no candongueiro ou na conta da água: quase sempre queremos saber **até quanto** podemos gastar ou **a partir de quando** compensa.',
 "**Passos:**\n\n1) **Lê** e identifica a incógnita (o que se pergunta?).\n\n2) **Traduz as palavras:**\n\n$$\\begin{array}{ll}\\text{no máximo, até, não mais de}&\\le\\\\ \\text{no mínimo, pelo menos}&\\ge\\\\ \\text{menos de, abaixo de}&<\\\\ \\text{mais de, acima de}&>\\end{array}$$\n\n3) **Escreve** a inequação.\n\n4) **Resolve.**\n\n5) **Interpreta:** se a incógnita conta objetos (cadernos, sacos), a resposta é **inteira**: no máximo arredonda-se para **baixo**; no mínimo, para **cima**.\n\n6) **Responde** com unidades (Kz, km, kWh).\n\nExemplo (táxi): 300 Kz + 150 Kz/km, com 1 500 Kz. $300+150k\\le1500\\Rightarrow k\\le8$. Máximo 8 km.\n\nExemplo (comparar planos): A: $2000+30x$; B: $500+50x$. A é mais barato se $2000+30x<500+50x$, isto é, $x>75$. A partir de 76 kWh.\n\nExemplo (lucro): receita $1100x$ maior que custo $800x+6000$ dá $x>20$: pelo menos 21 unidades.\n\n**Verificação:** substitui o valor-limite e o seguinte.\n\n**Erros comuns:** esquecer o custo fixo; arredondar para o lado errado; confundir ‘no mínimo’ com ‘mais de’.",
 'Em problemas, **‘no máximo’** equivale a $\\le$ e **‘no mínimo’** a $\\ge$. Se a incógnita for um número de objetos, a solução é inteira.',
 '$$\\text{custo fixo}+\\text{custo variável}\\cdot x\\ \\le\\ \\text{orçamento}\\qquad\\text{lucro}>0\\iff\\text{receita}>\\text{custo}$$',
 ['5 000 Kz, cadernos a 450 Kz: $450n\\le5000$, $n\\le11$.', 'Táxi: $300+150k\\le1500$, $k\\le8$.', 'Média: $\\frac{12+15+x}{3}\\ge14$, $x\\ge15$.',
  'Planos: $2000+30x<500+50x$, $x\\ge76$ kWh.', 'Retângulo: $4x+12\\le60$, $x\\le12$ m.', 'Lucro: $300x>6000$, $x\\ge21$ unidades.'],
 "Resolve connosco: **‘Uma lojista tem 60 000 Kz. Cada garrafão de óleo custa 4 800 Kz. Quantos pode comprar, no máximo?’**\n\n1) $n$ = número de garrafões.\n\n2) $4800n\\le60000$.\n\n3) $n\\le12{,}5$.\n\n4) São objetos inteiros: 12 garrafões.",
 '**Desafio.** Um técnico cobra 5 000 Kz de deslocação mais 2 500 Kz por hora. Outro cobra 1 000 Kz de deslocação mais 3 000 Kz por hora. A partir de quantas horas o primeiro fica mais barato?',
 ['traduzir expressões como no máximo e pelo menos', 'escrever a inequação do problema', 'resolver e arredondar no sentido correto', 'interpretar com unidades', 'comparar duas opções'], ex)
write(2, 27, A)
print('ok')
