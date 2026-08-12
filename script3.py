ft Flask,

app = Fla_name__)

ht = """
<!Dml>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Contact Process | Interactive Chemistry</title>

<style>
* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

html {
    scroll-behavior: smooth;
}

body {
    font-family: Arial, sans-serif;
    background: #eef3f6;
    color: #263238;
    line-height: 1.6;
}

/* NAVIGATION */

nav {
    position: sticky;
    top: 0;
    z-index: 100;
    background: #263238;
    padding: 15px;
    text-align: center;
}

nav a {
    color: white;
    text-decoration: none;
    margin: 0 12px;
    font-weight: bold;
}

nav a:hover {
    color: #80cbc4;
}

/* HERO */

.hero {
    min-height: 80vh;
    display: flex;
    justify-content: center;
    align-items: center;
    text-align: center;
    color: white;
    background: linear-gradient(135deg, #263238, #546e7a);
    padding: 40px;
}

.hero h1 {
    font-size: 60px;
    margin-bottom: 15px;
}

.hero p {
    font-size: 22px;
}

.button {
    display: inline-block;
    margin-top: 25px;
    padding: 14px 25px;
    background: #80cbc4;
    color: #263238;
    border-radius: 30px;
    text-decoration: none;
    font-weight: bold;
    cursor: pointer;
    border: none;
}

.button:hover {
    transform: scale(1.05);
}

/* SECTIONS */

.container {
    max-width: 1100px;
    margin: auto;
    padding: 50px 20px;
}

section {
    background: white;
    padding: 35px;
    margin-bottom: 35px;
    border-radius: 18px;
    box-shadow: 0 5px 20px rgba(0,0,0,0.08);
}

h2 {
    font-size: 32px;
    margin-bottom: 20px;
    color: #37474f;
}

h3 {
    margin: 15px 0 8px;
}

/* PROCESS */

.process {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
}

.process-card {
    padding: 25px;
    border-radius: 15px;
    background: #f4f6f7;
    cursor: pointer;
    transition: 0.3s;
}

.process-card:hover {
    transform: translateY(-8px);
}

.process-card.active {
    background: #d9f2ef;
    border: 2px solid #00897b;
}

.details {
    display: none;
    margin-top: 25px;
    padding: 25px;
    background: #e8f5f3;
    border-radius: 12px;
}

.details.show {
    display: block;
}

/* REACTION */

.reaction {
    text-align: center;
    padding: 25px;
    margin: 25px 0;
    background: #eceff1;
    border-radius: 15px;
    font-size: 25px;
    font-weight: bold;
}

.arrow {
    display: inline-block;
    padding: 0 15px;
    color: #00897b;
}

/* EQUILIBRIUM SIMULATOR */

.simulator {
    text-align: center;
}

.bar-container {
    margin: 30px 0;
}

.bar {
    width: 100%;
    height: 40px;
    background: #ddd;
    border-radius: 20px;
    overflow: hidden;
}

#so2bar {
    height: 100%;
    width: 50%;
    background: #78909c;
    float: left;
}

#so3bar {
    height: 100%;
    width: 50%;
    background: #00897b;
    float: left;
}

.controls {
    display: flex;
    fpx;
    background: #455a64;
    color: white;
    cursor: pointer;
}

.controls button:hover {
    background: #00897b;
}

.result {
    margin-top: 20px;
    padding: 20px;
    background: #e0f2f1;
    border-radius: 10px;
    font-weight: bold;
}

/* LE CHATELIER */

.factor {
    margin: 15px 0;
    padding: 20px;
    border-radius: 12px;
    background: #f5f5f5;
}

.factor button {
    margin-top: 10px;
    padding: 10px 15px;
    border: none;
    border-radius: 7px;
    cursor: pointer;
    background: #607d8b;
    color: white;
}

.factor button:hover {
    background: #00897b;
}

.factor-result {
    margin-top: 10px;
    font-weight: bold;
}

/* QUIZ */

.quiz-question {
    margin-bottom: 25px;
}

.quiz-question button {
    display: block;
    width: 100%;
    max-width: 600px;
    margin: 8px auto;
    padding: 12px;
    border: none;
    border-radius: 8px;
    background: #eceff1;
    cursor: pointer;
}

.quiz-question button:hover {
    background: #b2dfdb;
}

.quiz-result {
    margin-top: 25px;
    text-align: center;
    font-size: 22px;
    font-weight: bold;
}

/* REFERENCES */

.references a {
    color: #00796b;
}

/* FOOTER */

footer {
    text-align: center;
    padding: 30px;
    background: #263238;
    color: white;
}

/* MOBILE */

@media(max-width: 700px) {

    .hero h1 {
        font-size: 40px;
    }

    .process {
        grid-template-columns: 1fr;
    }

    nav a {
        display: block;
        margin: 7px;
    }
}
</style>
</head>


<body>

<!-- NAVIGATION -->

<nav>
    <a href="#about">About</a>
    <a href="#process">Process</a>
    <a href="#equilibrium">Equilibrium</a>
    <a href="#lechatelier">Le Chatelier</a>
    <a href="#quiz">Quiz</a>
</nav>


<!-- HERO -->

<header class="hero">

<div>

<h1>The Contact Process</h1>

<p>
An Interactive Exploration of Industrial Chemical Equilibrium
</p>

<a href="#process" class="button">
Explore the Process
</a>

</div>

</header>


<div class="container">


<!-- ABOUT -->

<section id="about">

<h2>What is the Contact Process?</h2>

<p>d in fertilizer production, batteries,
detergents, dyes, petroleum refining, and many other industries.
</p>

<div class="reaction">

Sulfur → SO₂ → SO₃ → H₂SO₄

</div>

</section>


<!-- PROCESS -->

<section id="process">

<h2>Interactive Process</h2>

<p>
Click each stage to learn what happens.
</p>

<div class="process">


<div class="process-card" onclick="showStep(1,this)">

<h3> Stage 1</h3>

<h3>Producing SO₂</h3>

<p>Burning sulfur</p>

</div>


<div class="process-card" onclick="showStep(2,this)">

<h3>️ Stage 2</h3>

<h3> Producing SO₃</h3>

<p>Equilibrium reaction</p>

</div>


<div class="process-card" onclick="showStep(3,this)">

<h3> Stage 3</h3>

<h3>Producing H₂SO₄</h3>

<p>Absorption and dilution</p>

</div>

</div>


<div id="step1" class="details">

<h3>Stage 1 — Formation of Sulfur Dioxide</h3>

<p>
Sulfur is burned in oxygen to produce sulfur dioxide.
</p>

<div class="reaction">

S + O₂ → SO₂

</div>

</div>


<div id="step2" class="details">

<h3>Stage 2 — Formation of Sulfur Trioxide</h3>

<p>
Sulfur dioxide reacts with oxygen in a reversible equilibrium reaction.
</p>

<div class="reaction">

2SO₂ + O₂ ⇌ 2SO₃

</div>

<p>
Vanadium(V) oxide (V₂O₅) is used as a catalyst.
The industrial temperature is approximately 450°C.
</p>

</div>


<div id="step3" class="details">

<h3>Stage 3 — Formation of Sulfuric Acid</h3>

<p>
SO₃ is absorbed into concentrated sulfuric acid to form oleum.
</p>

<div class="reaction">

SO₃ + H₂SO₄ → H₂S₂O₇

</div>

<p>
The oleum is then diluted with water.
</p>

<div class="reaction">

H₂S₂O₇ + H₂O → 2H₂SO₄

</div>

</div>

</section>


<!-- EQUILIBRIUM -->

<section id="equilibrium">

<h2> Equilibrium Simulator</h2>

<p>
The key equilibrium reaction is:
</p>

<div class="reaction">

2SO₂(g) + O₂(g) ⇌ 2SO₃(g)

</div>

<p>
Use the controls below to see how changing conditions affects
the equilibrium.
</p>


<div class="simulator">

<div class="bar-container">

<p><strong>SO₂ + O₂</strong></p>

<div class="bar">

<div id="so2bar"></div>

<div id="so3bar"></div>

</div>

<p>
SO₃ production:
<span id="percentage">50%</span>
</p>

</div>


<div class="controls">

<button onclick="shift('right')">
Add O₂
</button>

<button onclick="shift('left')">
Remove O₂
</button>

<button onclick="shift('right')">
Remove SO₃
</button>

<button onclick="shift('left')">
Add SO₃
</button>

</div>


<div id="simresult" class="result">

The system is currently at equilibrium.

</div>

</div>

</section>


<!-- LE CHATELIER -->

<section id="lechatelier">

<hLe Chatelier's Principle</h2>

<p>
Le Chatelier's Principle states that when a system at equilibrium
experiences a change, the system shifts in a direction that
counteracts that change.
</p>


<div class="factor">

<h3> Temperature</h3>

<p>
The forward reaction is exothermic.
</p>

<button onclick="explain('temperature')">
What happens?
</button>

<div id="temperature" class="factor-result"></div>

</div>


<div class="factor">

<h3> Pressure</h

<p>
There are 3 moles of gas on the reactant side and 2 moles
on the product side.
</p>

<button onclick="explain('pressure')">
What happens?
</button>

<div id="pressure" class="factor-result"></div>

</div>


<div class="factor">

<h3> Concentration</h3>

<p>
Changing the concentration of a reactant or product affects
the equilibrium position.
</p>

<button onclick="explain('concentration')">
What happens?
</button>

<div id="concentration" class="factor-result"></div>

</di


<div class="factor">

<h3> Catalyst</h3>

<p>
V₂O₅ is used as a catalyst.
</p>

<button onclick="explain('catalyst')">
What happens?
</button>

<div id="catalyst" class="factor-result"></div>

</div>

</section>


<!-- INDUSTRIAL CONDITIONS -->

<section>

<h2> Industrial Conditions</h2>

<table style="width:100%; border-collapse:collapse;">

<tr>
<th style="padding:12px; background:#455a64; color:white;">
Factor
</th>

<th style="padding:12px; background:#455a64; color:white;">
Industrial Choice
</th>

<th style="padding:12px; background:#455a64; color:white;">
Reason
</th>
</tr>

<tr>
<td style="padding:12px;">
Temperature
</td>

<td style="padding:12px;">
≈ 450°C
</td>

<td style="padding:12px;">
Balances reaction rate and product yield.
</td>
</tr>

<tr>
<td style="padding:12px;">
Catalyst
</td>

<td style="padding:12px;">
V₂O₅
</td>

<td style="padding:12px;">
Increases reaction rate.
</td>
</tr>

tr>
<td style="padding:12px;">
Pressure
</td>

<td style="padding:12px;">
Moderate pressure
</td>

<td style="padding:12px;">
Improves SO₃ formation without excessive cost.
</td>
</tr>

</table>

</section>


<!-- QUIZ -->

<section id="quiz">

<h2> Test Your Knowledge</h2>

<div class="quiz-question">

<h3>1. What is the main product of the Contact Process?</h3>

<button onclick="answer(1,false)">
Sulfur dioxide
</button>

<button onclick="answer(1,true)">
Sulfuric acid
</button>

<button onclick="answer(1,false)">
Oxygen
</but

</div>


<div class="quiz-question">

<h3>2. Which catalyst is commonly used?</h3>

<button onclick="answer(2,false)">
Iron
</button>

<button onclick="answer(2,true)">
Vanadium(V) oxide
</button>

<button onclick="answer(2,false)">
Copper
</bton>

</div>


<div class="quion">

<h3>3. What happens when pressure increases?</h3>

<button onclick="answer(3,true)">
Equilibrium shifts toward SO₃
</button>

<button onclick="answer(3,false)">
Equilibrium shifts toward SO₂
</button>

<button onclick="answer(3,false)">
Nothing happens
</button>

</div>


<div class="quiz-question">

<h4>4. Test</h3>

<button onclick="answer(4,true)">
Kayal
</button>

<button onclick="answer(4,false)">
Takinoo
</button>

<button onclick="answer(4,false)">
Villea
</button>

</div>
<div id="quizResult" class="quiz-result">
Answer the questions!
</div>

</section>


<!-- REFERENCES -->

<section class="references">

<h2> References</h2>

<ul>

<li>
<a href="https://www.britannica.com/science/contact-process"
target="_blank">
Encyclopaedia Britannica — Contact Process
</a>
</li>

<li>
<a href="https://www.chemguide.co.uk/physical/equilibria/contact.html"
target="_blank">
Chemguide — The Contact Process
</a>
</li>

<li>
<a href="https://edu.rsc.org/resources/the-contact-process/4014.article"
target="_blank">
Royal Society of Chemistry — The Contact Process
</a>
</li>

</ul>

</section>

</div>


<footer>

<p>
Contact Process — Interactive Chemistry Website
</p>

<p>
Chemical Equilibrium • Le Chatelier's Principle • Industrial Chemistry
</p>

</footer>


<script>

/* PROCESS */

function showStep(step, element) {

    document.querySelectorAll(".details").forEach(
        x => x.classList.remove("show")
    );

    document.querySelectorAll(".process-card").forEach(
        x => x.classList.remove("active")
    );

    document.getElementById("step" + step)
        .classList.add("show");

    element.classList.add("active");
}


/* EQUILIBRIUM SIMULATOR */

let percentage = 50;

function shift(direction) {

    if (direction === "right") {

        percentage += 10;

        if (percentage > 90)
            percentage = 90;

        document.getElementById("simresult").innerHTML =
            "⬅The equilibrium shifts RIGHT, producing more SO₃.";

    } else {

        percentage -= 10;

        if (percentage < 10)
            percentage = 10;

        document.getElementById("simresult").innerHTML =
            "➡The equilibrium shifts LEFT, producing more reactants.";
    }

    document.getE"so3bar").style.width =
        percentage + "%";

    document.getElementById("so2bar").style.width =
        (100 - percentage) + "%";

    document.getElementById("percentage").innerHTML =
        percentage + "%";
}


/* LE CHATELIER */

function explain(type) {

    let message = "";

    if (type === "temperature") {

        message =
        "Because the forward reaction is exothermic, decreasing temperature favors SO₃ formation. However, industry uses about 450°C as a compromise between yield and reaction rate.";

    }

    if (type === "pressure") {

        message =
        "Increasing pressure shifts equilibrium toward SO₃ because the product side contains fewer gas molecules.";

    }

    if (type === "concentration") {

        message =
        "Adding a reactant shifts equilibrium toward products. Removing SO₃ also causes the system to produce more SO₃.";

    }

    if (type === "catalyst") {

        message =
        "V₂O₅ increases the rate at which equilibrium is reached. It does NOT change the equilibrium position or equilibrium yield.";

    }

    document.getElemenHTML = message;
}


/* QUIZ */

let score = 0;
let answered = {};

function answer(question, correct) {

    if (answered[question])
        return;

    answered[question] = true;

    if (correct) {
        score++;
    }

    document.getElementById("quizResult").innerHTML =
        "Score: " + score + " / 10";

    if (Object.keys(answered).length === 10) {

         (score  10) {

            document.getElementById("quizResult").innerHTML =
                "Perfect! You got 10/10!";

        } else if (score === 5) {

            document.getElementById("quizResult").innerHTML =
                "Great job! You got 5/10.";

        } else 

            document.getElementById("quizResult").innerHTML =
                "Keep studying! You got " + score + "/3.";

        }
    }
}

</script>


/* EQUILIBRIUM SIMULATOR */

let percentage = 50;

function shift(direction) {
    // ... your existing code ...
}


/* LE CHATELIER */

function explain(type) {
    // ... your existing code ...
}


/* QUIZ */

function answer(question, correct) {
    // ... your existing code ...
}

</script>
</body>
</html>
"""
ugf  i i, els pri [ro ikkj] 8ya ife pri ane on fun er dfs ad gfsj sofigjh [oigehporsdh oishsoi]
osgb sojpgnsojgnso piousdgipousghbiou pioughaiughdisagbsdiljb aoiughasiubgsdiuojg adioughadiughdaipoug hjdhb saer kjdf
lo ifele dkf g4erq ljsngf ;lwrjgbwrk;ljg wret wrty wrt wt wrt wrt ewry ety ery et yety ety rtey rty rty rt yrt yrt yrt yrt yr tyr ty rty rty rty rty rt yr ytr er teryte
tyhlkjylekyjlek elyknelyk elrkynel ylekrnyly lky elm hger ylkre ghleg  krg l glkg erlg kn ger glrk glrew grklg lm grklg erml gelg lrm grlk glm gleg lr gleg r gl getattr()
trj
 rj

 rjrturewtluk et;ykjet lekyjeol5 peryj ;peki5yj ik j j j j j jey r erw re er re re re ye yew y ery  ery ery ery
 j rj r5j ey ey ery er ywer y324 67eth fgn w4ety 34 yt jer y234 6357 tr yut h34 terh  uyhg uhfg uyf uyfu
iutf iutf iytfi u iutfiuytfri yfiuy iuyf iuy giuy fiuy fiuygf iuy gouyug iuytfiu yfukgf f kjhg  iy gkjy gjkhgjh gjhg kjh gjkhg jkhgjkhgkjhg kjhg loiupoi8 yiuy fjhgv
iuyfiu uy goyig oiy giu goiuyg oiu giug oiu goiu goiu giu goiug u gi gliu goiu goi g
@ap.r(/ pojbn 0[ih oi ouh ouhi ouh ioi ytes 9yf 9086r9 utrd iytf uytgv itf iutyf uy iyutfguy uytfut ruytf
 uytrdfuy uytrfyu fgiytde y  i7tf ju h fcvy fgytf ygbfv yyutugf yfy ygf yhgf y yt ygf ygv hg cygf ygfuy t7y ugh yu
i 7gufgh jhgf hjgf hgf jghf hg fyt jjhgf jh jv bvv jv bv nhbv nbv vj y m jy r h  [poij poijp  - ]\ = oij o o o o o o o o o oo o o ]
de hoe():
    retu render_tplate_stg(html)

ugf
i
i, els
pri[ro
ikkj] 8
ya
ife
pri
ane
on
fun
er
dfs
ad
gfsj
sofigjh[oigehporsdh
oishsoi]
osgb
sojpgnsojgnso
piousdgipousghbiou
pioughaiughdisagbsdiljb
aoiughasiubgsdiuojg
adioughadiughdaipoug
hjdhb
saer
kjdf
lo
ifele
dkf
g4erq
ljsngf;
lwrjgbwrk;
ljg
wret
wrty
wrt
wt
wrt
wrt
ewry
ety
ery
et
yety
ety
rtey
rty
rty
rt
yrt
yrt
yrt
yrt
yr
tyr
ty
rty
rty
rty
rty
rt
yr
ytr
er
teryte
tyhlkjylekyjlek
elyknelyk
elrkynel
ylekrnyly
lky
elm
hger
ylkre
ghleg
krg
l
glkg
erlg
kn
ger
glrk
glrew
grklg
lm
grklg
erml
gelg
lrm
grlk
glm
gleg
lr
gleg
r
gl
getattr()
trj
rj

rjrturewtluk
et;
ykjet
lekyjeol5
peryj;
peki5yj
ik
j
j
j
j
j
jey
r
erw
re
er
re
re
re
ye
yew
y
ery
ery
ery
ery
j
rj
r5j
ey
ey
ery
er
ywer
y324
67
eth
fgn
w4ety
34
yt
jer
y234
6357
tr
yut
h34
terh
uyhg
uhfg
uyf
uyfu
iutf
iutf
iytfi
u
iutfiuytfri
yfiuy
iuyf
iuy
giuy
fiuy
fiuygf
iuy
gouyug
iuytfiu
yfukgf
f
kjhg
iy
gkjy
gjkhgjh
gjhg
kjh
gjkhg
jkhgjkhgkjhg
kjhg
loiupoi8
yiuy
fjhgv
iuyfiu
uy
goyig
oiy
giu
goiuyg
oiu
giug
oiu
goiu
goiu
giu
goiug
u
gi
gliu
goiu
goi
g


@ap.r( / pojbn


0[ih
oi
ouh
ouhi
ouh
ioi
ytes
9
yf
9086
r9
utrd
iytf
uytgv
itf
iutyf
uy
iyutfguy
uytfut
ruytf
uytrdfuy
uytrfyu
fgiytde
y
i7tf
ju
h
fcvy
fgytf
ygbfv
yyutugf
yfy
ygf
yhgf
y
yt
ygf
ygv
hg
cygf
ygfuy
t7y
ugh
yu
i
7
gufgh
jhgf
hjgf
hgf
jghf
hg
fyt
jjhgf
jh
jv
bvv
jv
bv
nhbv
nbv
vj
y
m
jy
r
h[poij
poijp -]\ = oij
o
o
o
o
o
o
o
o
o
oo
o
o]
de
hoe():
retu
render_tplate_stg(html)


f __na == __main__iohv
    app.run(debuTrue)
"

a.run(deTrue

