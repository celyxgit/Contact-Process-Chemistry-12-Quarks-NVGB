from flask import Flask, render_template_string

app = Flask(__name__)

html = r"""
<!DOCTYPE html>
<html lang="en">

<head>

<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Contact Process | Interactive Chemistry</title>

<style>

/* =========================================================
   GLOBAL
========================================================= */

* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

html {
    scroll-behavior: smooth;
}

body {
    font-family: Arial, Helvetica, sans-serif;
    background: #eef3f6;
    color: #263238;
    line-height: 1.7;
}

a {
    color: inherit;
}

section {
    scroll-margin-top: 90px;
}

.container {
    max-width: 1200px;
    margin: auto;
    padding: 50px 20px;
}


/* =========================================================
   NAVIGATION
========================================================= */

nav {
    position: sticky;
    top: 0;
    z-index: 999;

    background: rgba(20, 31, 36, 0.97);

    backdrop-filter: blur(10px);

    padding: 15px 20px;

    text-align: center;

    box-shadow: 0 3px 15px rgba(0,0,0,0.2);
}

nav a {
    color: white;

    text-decoration: none;

    margin: 0 9px;

    font-weight: bold;

    font-size: 14px;

    transition: 0.25s;
}

nav a:hover {
    color: #80cbc4;
}


/* =========================================================
   HERO
========================================================= */

.hero {

    min-height: 88vh;

    display: flex;

    justify-content: center;

    align-items: center;

    text-align: center;

    color: white;

    padding: 60px 20px;

    position: relative;

    overflow: hidden;

    background:
        linear-gradient(
            rgba(20, 32, 37, 0.80),
            rgba(20, 32, 37, 0.90)
        ),
        url("https://commons.wikimedia.org/wiki/Special:FilePath/Sulfuric_acid_plant.jpg")
        center/cover no-repeat;

    background-color: #263238;
}

.hero::before {

    content: "";

    position: absolute;

    width: 500px;

    height: 500px;

    border-radius: 50%;

    background: rgba(128, 203, 196, 0.12);

    top: -200px;

    right: -150px;

    animation: float 7s ease-in-out infinite;
}

.hero::after {

    content: "";

    position: absolute;

    width: 350px;

    height: 350px;

    border-radius: 50%;

    background: rgba(0, 137, 123, 0.10);

    bottom: -170px;

    left: -100px;

    animation: float 9s ease-in-out infinite reverse;
}

.hero-content {

    max-width: 900px;

    position: relative;

    z-index: 2;
}

.hero-badge {

    display: inline-block;

    padding: 8px 16px;

    border: 1px solid rgba(255,255,255,0.4);

    border-radius: 30px;

    background: rgba(255,255,255,0.08);

    margin-bottom: 20px;

    font-size: 14px;

    letter-spacing: 1px;
}

.hero h1 {

    font-size: clamp(45px, 8vw, 78px);

    line-height: 1.05;

    margin-bottom: 20px;
}

.hero h1 span {
    color: #80cbc4;
}

.hero p {

    font-size: clamp(17px, 2vw, 23px);

    max-width: 760px;

    margin: auto;

    color: #e0f2f1;
}

.hero-buttons {
    margin-top: 30px;
}

.button {

    display: inline-block;

    padding: 14px 25px;

    background: #80cbc4;

    color: #173036;

    border-radius: 30px;

    text-decoration: none;

    font-weight: bold;

    cursor: pointer;

    border: none;

    margin: 5px;

    transition: 0.3s;
}

.button:hover {

    transform: translateY(-3px) scale(1.03);

    box-shadow: 0 10px 25px rgba(0,0,0,0.2);
}

.button.secondary {

    background: rgba(255,255,255,0.12);

    color: white;

    border: 1px solid rgba(255,255,255,0.4);
}


/* =========================================================
   SECTIONS
========================================================= */

section.card-section {

    background: white;

    padding: 40px;

    margin-bottom: 35px;

    border-radius: 22px;

    box-shadow: 0 7px 25px rgba(0,0,0,0.07);

    animation: fadeUp 0.7s ease both;
}

.section-label {

    color: #00897b;

    font-weight: bold;

    text-transform: uppercase;

    letter-spacing: 2px;

    font-size: 13px;

    margin-bottom: 5px;
}

h2 {

    font-size: clamp(28px, 4vw, 38px);

    margin-bottom: 18px;

    color: #263238;
}

h3 {

    margin: 12px 0 8px;

    color: #37474f;
}

.highlight {

    color: #00897b;

    font-weight: bold;
}


/* =========================================================
   FACT CARDS
========================================================= */

.fact-grid {

    display: grid;

    grid-template-columns: repeat(4, 1fr);

    gap: 15px;

    margin-top: 30px;
}

.fact {

    padding: 22px;

    background: #f5f9f9;

    border-radius: 15px;

    border-top: 4px solid #00897b;

    text-align: center;

    transition: 0.3s;
}

.fact:hover {

    transform: translateY(-5px);

    box-shadow: 0 8px 20px rgba(0,0,0,0.08);
}

.fact .number {

    font-size: 28px;

    font-weight: bold;

    color: #00897b;
}


/* =========================================================
   REACTION
========================================================= */

.reaction {

    text-align: center;

    padding: 25px;

    margin: 25px 0;

    background: #edf3f4;

    border-radius: 15px;

    font-size: clamp(18px, 3vw, 27px);

    font-weight: bold;

    overflow-x: auto;
}

.reaction small {

    display: block;

    margin-top: 8px;

    font-size: 14px;

    color: #607d8b;

    font-weight: normal;
}


/* =========================================================
   PROCESS FLOW
========================================================= */

.process-flow {

    display: flex;

    align-items: center;

    justify-content: center;

    gap: 10px;

    flex-wrap: wrap;

    margin: 35px 0;
}

.flow-box {

    min-width: 170px;

    padding: 22px;

    text-align: center;

    border-radius: 18px;

    background: #f4f7f8;

    border: 2px solid #d7e0e3;

    transition: 0.3s;
}

.flow-box:hover {

    transform: translateY(-6px);

    border-color: #00897b;
}

.flow-box strong {

    display: block;

    font-size: 20px;

    color: #00695c;
}

.arrow {

    font-size: 28px;

    color: #00897b;

    font-weight: bold;
}


/* =========================================================
   PROCESS CARDS
========================================================= */

.process {

    display: grid;

    grid-template-columns: repeat(3, 1fr);

    gap: 20px;

    margin-top: 25px;
}

.process-card {

    padding: 28px;

    border-radius: 18px;

    background: #f4f6f7;

    cursor: pointer;

    transition: 0.3s;

    border: 2px solid transparent;

    position: relative;

    overflow: hidden;
}

.process-card::before {

    content: "";

    position: absolute;

    height: 4px;

    left: 0;

    right: 0;

    top: 0;

    background: #80cbc4;
}

.process-card:hover {

    transform: translateY(-8px);

    box-shadow: 0 10px 25px rgba(0,0,0,0.08);
}

.process-card.active {

    background: #d9f2ef;

    border-color: #00897b;
}

.stage-number {

    font-size: 13px;

    color: #00897b;

    font-weight: bold;

    text-transform: uppercase;
}

.details {

    display: none;

    margin-top: 25px;

    padding: 28px;

    background: #e8f5f3;

    border-radius: 15px;

    border-left: 5px solid #00897b;
}

.details.show {

    display: block;

    animation: fadeUp 0.4s ease;
}


/* =========================================================
   INDUSTRIAL DIAGRAM
========================================================= */

.diagram {

    margin-top: 30px;

    padding: 30px;

    background: #f6f8f9;

    border-radius: 20px;
}

.diagram-row {

    display: grid;

    grid-template-columns:
        1fr
        50px
        1fr
        50px
        1fr
        50px
        1fr;

    gap: 10px;

    align-items: center;
}

.machine {

    min-height: 150px;

    display: flex;

    flex-direction: column;

    justify-content: center;

    align-items: center;

    text-align: center;

    padding: 15px;

    border-radius: 15px;

    background: white;

    border: 2px solid #dce5e7;

    box-shadow: 0 5px 15px rgba(0,0,0,0.05);

    transition: 0.3s;
}

.machine:hover {

    transform: translateY(-6px);

    border-color: #00897b;
}

.machine-icon {

    width: 55px;

    height: 55px;

    display: flex;

    justify-content: center;

    align-items: center;

    border-radius: 50%;

    background: #e0f2f1;

    color: #00695c;

    font-size: 22px;

    font-weight: bold;

    margin-bottom: 10px;
}

.diagram-arrow {

    text-align: center;

    color: #00897b;

    font-size: 28px;

    font-weight: bold;
}


/* =========================================================
   SIMULATOR
========================================================= */

.simulator {

    margin-top: 30px;

    padding: 30px;

    background: #f6f9fa;

    border-radius: 18px;
}

.simulator-status {

    padding: 15px;

    border-radius: 12px;

    background: #e0f2f1;

    text-align: center;

    font-weight: bold;

    margin-bottom: 25px;
}

.bar-container {
    margin: 30px 0;
}

.bar-labels {

    display: flex;

    justify-content: space-between;

    margin-bottom: 8px;

    font-weight: bold;
}

.bar {

    width: 100%;

    height: 45px;

    background: #ddd;

    border-radius: 25px;

    overflow: hidden;

    display: flex;
}

#so2bar {

    height: 100%;

    width: 50%;

    background: #78909c;

    transition: width 0.5s ease;
}

#so3bar {

    height: 100%;

    width: 50%;

    background: #00897b;

    transition: width 0.5s ease;
}

.percentage {

    text-align: center;

    margin-top: 10px;

    font-size: 18px;

    font-weight: bold;
}

.controls {

    display: flex;

    flex-wrap: wrap;

    justify-content: center;

    gap: 10px;

    margin-top: 20px;
}

.controls button,
.factor button {

    padding: 12px 18px;

    border: none;

    border-radius: 10px;

    background: #455a64;

    color: white;

    cursor: pointer;

    font-weight: bold;

    transition: 0.25s;
}

.controls button:hover,
.factor button:hover {

    background: #00897b;

    transform: translateY(-2px);
}

.result {

    margin-top: 20px;

    padding: 20px;

    background: #e0f2f1;

    border-radius: 12px;

    font-weight: bold;

    text-align: center;
}


/* =========================================================
   LE CHATELIER
========================================================= */

.factor {

    margin: 18px 0;

    padding: 22px;

    border-radius: 15px;

    background: #f5f7f8;

    border-left: 5px solid #90a4ae;
}

.factor-result {

    margin-top: 14px;

    padding: 15px;

    font-weight: bold;

    background: white;

    border-radius: 10px;

    display: none;
}

.factor-result.show {

    display: block;

    animation: fadeUp 0.3s ease;
}


/* =========================================================
   TABLE
========================================================= */

.table-wrapper {
    overflow-x: auto;
}

table {

    width: 100%;

    border-collapse: collapse;

    min-width: 700px;
}

th {

    padding: 14px;

    background: #37474f;

    color: white;

    text-align: left;
}

td {

    padding: 14px;

    border: 1px solid #dce2e4;
}

tr:nth-child(even) {

    background: #f6f8f9;
}


/* =========================================================
   GREEN CHEMISTRY
========================================================= */

.green-grid {

    display: grid;

    grid-template-columns: repeat(3, 1fr);

    gap: 20px;

    margin-top: 25px;
}

.green-card {

    padding: 25px;

    background: #f1f8f6;

    border-radius: 15px;

    border-left: 5px solid #00897b;

    transition: 0.3s;
}

.green-card:hover {

    transform: translateY(-5px);

    box-shadow: 0 8px 20px rgba(0,0,0,0.08);
}

.green-card h3 {

    color: #00695c;
}

.green-summary {

    margin-top: 30px;

    padding: 25px;

    background: #e0f2f1;

    border-radius: 15px;

    text-align: center;
}


/* =========================================================
   APPLICATIONS
========================================================= */

.application-grid {

    display: grid;

    grid-template-columns: repeat(3, 1fr);

    gap: 18px;

    margin-top: 25px;
}

.application {

    padding: 25px;

    border-radius: 15px;

    background: linear-gradient(
        145deg,
        #f7f9fa,
        #edf3f4
    );

    transition: 0.3s;
}

.application:hover {

    transform: translateY(-5px);

    box-shadow: 0 8px 20px rgba(0,0,0,0.08);
}

.application-icon {

    width: 55px;

    height: 55px;

    display: flex;

    justify-content: center;

    align-items: center;

    border-radius: 50%;

    background: #e0f2f1;

    color: #00695c;

    font-size: 21px;

    font-weight: bold;
}


/* =========================================================
   QUIZ
========================================================= */

.progress-wrapper {

    background: #e0e0e0;

    height: 12px;

    border-radius: 10px;

    overflow: hidden;

    margin: 20px 0 30px;
}

#quizProgress {

    height: 100%;

    width: 0%;

    background: #00897b;

    transition: width 0.4s;
}

.quiz-question {

    margin-bottom: 35px;

    padding: 25px;

    background: #f7f9fa;

    border-radius: 15px;
}

.quiz-question button {

    display: block;

    width: 100%;

    max-width: 700px;

    margin: 9px auto;

    padding: 13px;

    border: 2px solid transparent;

    border-radius: 10px;

    background: #eceff1;

    cursor: pointer;

    font-size: 16px;

    text-align: left;

    transition: 0.2s;
}

.quiz-question button:hover:not(:disabled) {

    background: #b2dfdb;
}

.quiz-question button.correct {

    background: #43a047;

    color: white;

    border-color: #2e7d32;
}

.quiz-question button.wrong {

    background: #e53935;

    color: white;

    border-color: #c62828;
}

.quiz-question button:disabled {

    cursor: not-allowed;
}

.explanation {

    display: none;

    margin-top: 12px;

    padding: 14px;

    background: white;

    border-radius: 10px;

    color: #455a64;
}

.explanation.show {

    display: block;
}

.quiz-result {

    margin-top: 25px;

    padding: 25px;

    text-align: center;

    font-size: 23px;

    font-weight: bold;

    background: #e0f2f1;

    border-radius: 12px;
}

.retake-button {

    display: none;

    margin: 20px auto 0;

    padding: 13px 22px;

    border: none;

    border-radius: 10px;

    background: #00897b;

    color: white;

    cursor: pointer;

    font-weight: bold;
}


/* =========================================================
   REFERENCES
========================================================= */

.references ul {

    padding-left: 25px;
}

.references li {

    margin: 12px 0;
}

.references a {

    color: #00796b;

    font-weight: bold;
}

.reference-note {

    margin-top: 20px;

    padding: 15px;

    background: #f1f5f6;

    border-radius: 10px;

    font-size: 14px;
}


/* =========================================================
   BACK TO TOP
========================================================= */

#topButton {

    position: fixed;

    right: 20px;

    bottom: 20px;

    width: 48px;

    height: 48px;

    border: none;

    border-radius: 50%;

    background: #00897b;

    color: white;

    font-size: 20px;

    cursor: pointer;

    display: none;

    z-index: 900;

    box-shadow: 0 5px 15px rgba(0,0,0,0.2);
}


/* =========================================================
   FOOTER
========================================================= */

footer {

    text-align: center;

    padding: 40px 20px;

    background: #263238;

    color: white;
}

footer strong {

    color: #80cbc4;
}


/* =========================================================
   ANIMATIONS
========================================================= */

@keyframes fadeUp {

    from {

        opacity: 0;

        transform: translateY(20px);

    }

    to {

        opacity: 1;

        transform: translateY(0);

    }

}

@keyframes float {

    0%, 100% {

        transform: translateY(0);

    }

    50% {

        transform: translateY(20px);

    }

}


/* =========================================================
   RESPONSIVE
========================================================= */

@media (max-width: 1000px) {

    .fact-grid {

        grid-template-columns: repeat(2, 1fr);

    }

    .green-grid {

        grid-template-columns: repeat(2, 1fr);

    }

    .application-grid {

        grid-template-columns: repeat(2, 1fr);

    }

    .diagram-row {

        grid-template-columns:
            1fr
            40px
            1fr;

    }

    .diagram-arrow {

        transform: none;

    }

}

@media (max-width: 700px) {

    nav {

        padding: 10px;

    }

    nav a {

        display: inline-block;

        margin: 4px 5px;

        font-size: 12px;

    }

    .hero {

        min-height: 80vh;

    }

    .container {

        padding: 25px 12px;

    }

    section.card-section {

        padding: 25px 18px;

    }

    .green-grid,
    .application-grid {

        grid-template-columns: 1fr;

    }

    .fact-grid {

        grid-template-columns: 1fr;

    }

    .process {

        grid-template-columns: 1fr;

    }

    .process-flow {

        flex-direction: column;

    }

    .arrow {

        transform: rotate(90deg);

    }

    .diagram-row {

        grid-template-columns: 1fr;

    }

    .diagram-arrow {

        transform: rotate(90deg);

    }

    .controls {

        flex-direction: column;

    }

    .controls button {

        width: 100%;

    }

    .factor button {

        width: 100%;

    }

    .reaction {

        font-size: 18px;

    }

}

</style>

</head>


<body>


<!-- =====================================================
     NAVIGATION
===================================================== -->

<nav>

    <a href="#about">About</a>

    <a href="#process">Process</a>

    <a href="#equilibrium">Equilibrium</a>

    <a href="#lechatelier">Le Chatelier</a>

    <a href="#conditions">Conditions</a>

    <a href="#green">Green Chemistry</a>

    <a href="#applications">Applications</a>

    <a href="#quiz">Quiz</a>

    <a href="#references">References</a>

</nav>


<!-- =====================================================
     HERO
===================================================== -->

<header class="hero">

    <div class="hero-content">

        <div class="hero-badge">

            INDUSTRIAL CHEMISTRY
            •
            CHEMICAL EQUILIBRIUM

        </div>

        <h1>

            The <span>Contact Process</span>

        </h1>

        <p>

            An interactive exploration of how sulfuric acid is produced
            and how chemical equilibrium, Le Chatelier's Principle,
            catalysts, and Green Chemistry influence industrial production.

        </p>

        <div class="hero-buttons">

            <a href="#process" class="button">

                Explore the Process

            </a>

            <a href="#equilibrium" class="button secondary">

                Try the Simulator

            </a>

        </div>

    </div>

</header>


<div class="container">


<!-- =====================================================
     ABOUT
===================================================== -->

<section id="about" class="card-section">

    <div class="section-label">

        Introduction

    </div>

    <h2>

        What is the Contact Process?

    </h2>

    <p>

        The <strong>Contact Process</strong> is the major industrial
        method used to manufacture concentrated
        <strong>sulfuric acid (H₂SO₄)</strong>.

    </p>

    <p style="margin-top:15px;">

        The process converts sulfur-containing feedstock into
        sulfur dioxide (SO₂), oxidizes SO₂ to sulfur trioxide (SO₃),
        and then converts SO₃ into sulfuric acid.

    </p>

    <div class="reaction">

        S → SO₂ → SO₃ → H₂SO₄

        <small>

            The overall industrial pathway

        </small>

    </div>

    <div class="fact-grid">

        <div class="fact">

            <div class="number">

                SO₂

            </div>

            <p>

                Intermediate gas

            </p>

        </div>


        <div class="fact">

            <div class="number">

                SO₃

            </div>

            <p>

                Key equilibrium product

            </p>

        </div>


        <div class="fact">

            <div class="number">

                V₂O₅

            </div>

            <p>

                Industrial catalyst

            </p>

        </div>


        <div class="fact">

            <div class="number">

                H₂SO₄

            </div>

            <p>

                Final product

            </p>

        </div>

    </div>

</section>


<!-- =====================================================
     PROCESS
===================================================== -->

<section id="process" class="card-section">

    <div class="section-label">

        Industrial pathway

    </div>

    <h2>

        How the Contact Process Works

    </h2>

    <p>

        The production of sulfuric acid can be divided into three
        major chemical stages.

    </p>


    <div class="process-flow">

        <div class="flow-box">

            <strong>Stage 1</strong>

            Sulfur dioxide

            <br>

            <span>S + O₂ → SO₂</span>

        </div>


        <div class="arrow">

            →

        </div>


        <div class="flow-box">

            <strong>Stage 2</strong>

            Sulfur trioxide

            <br>

            <span>2SO₂ + O₂ ⇌ 2SO₃</span>

        </div>


        <div class="arrow">

            →

        </div>


        <div class="flow-box">

            <strong>Stage 3</strong>

            Sulfuric acid

            <br>

            <span>SO₃ → H₂SO₄</span>

        </div>

    </div>


    <div class="process">

        <div class="process-card"
             onclick="showStep(1, this)">

            <div class="stage-number">

                Stage 01

            </div>

            <h3>

                Producing SO₂

            </h3>

            <p>

                Sulfur is burned in oxygen-rich air.

            </p>

        </div>


        <div class="process-card"
             onclick="showStep(2, this)">

            <div class="stage-number">

                Stage 02

            </div>

            <h3>

                Producing SO₃

            </h3>

            <p>

                SO₂ reacts reversibly with oxygen.

            </p>

        </div>


        <div class="process-card"
             onclick="showStep(3, this)">

            <div class="stage-number">

                Stage 03

            </div>

            <h3>

                Producing H₂SO₄

            </h3>

            <p>

                SO₃ is absorbed into concentrated sulfuric acid.

            </p>

        </div>

    </div>


    <div id="step1" class="details">

        <h3>

            Stage 1 — Formation of Sulfur Dioxide

        </h3>

        <p>

            Sulfur can be burned in air to produce sulfur dioxide.
            An excess of air supplies oxygen for the following stage.

        </p>

        <div class="reaction">

            S(s) + O₂(g) → SO₂(g)

        </div>

        <p>

            Industrial feedstocks can also include sulfur-containing
            ores or gases, depending on the plant.

        </p>

    </div>


    <div id="step2" class="details">

        <h3>

            Stage 2 — Formation of Sulfur Trioxide

        </h3>

        <p>

            This is the most important equilibrium stage for studying
            chemical equilibrium in the Contact Process.

        </p>

        <div class="reaction">

            2SO₂(g) + O₂(g) ⇌ 2SO₃(g)

            <small>

                Forward reaction is exothermic.

            </small>

        </div>

        <p>

            Vanadium(V) oxide, V₂O₅, is used as a heterogeneous catalyst.
            A temperature around 400–450°C provides a practical compromise
            between equilibrium yield and reaction rate.

        </p>

    </div>


    <div id="step3" class="details">

        <h3>

            Stage 3 — Formation of Sulfuric Acid

        </h3>

        <p>

            Sulfur trioxide is not simply bubbled directly into water
            on an industrial scale because the reaction is extremely
            vigorous and can produce a difficult-to-control acid mist.

        </p>

        <div class="reaction">

            SO₃ + H₂SO₄ → H₂S₂O₇

        </div>

        <p>

            The product is oleum, also called fuming sulfuric acid.

        </p>

        <div class="reaction">

            H₂S₂O₇ + H₂O → 2H₂SO₄

        </div>

    </div>

</section>


<!-- =====================================================
     INDUSTRIAL DIAGRAM
===================================================== -->

<section class="card-section">

    <div class="section-label">

        Visual process

    </div>

    <h2>

        Simplified Industrial Process

    </h2>

    <p>

        This diagram represents the major equipment and transformations
        involved in a simplified Contact Process plant.

    </p>


    <div class="diagram">

        <div class="diagram-row">

            <div class="machine">

                <div class="machine-icon">

                    S

                </div>

                <strong>

                    Sulfur Burner

                </strong>

                <p>

                    Produces SO₂

                </p>

            </div>


            <div class="diagram-arrow">

                →

            </div>


            <div class="machine">

                <div class="machine-icon">

                    G

                </div>

                <strong>

                    Gas Cleaning

                </strong>

                <p>

                    Removes impurities

                </p>

            </div>


            <div class="diagram-arrow">

                →

            </div>


            <div class="machine">

                <div class="machine-icon">

                    V

                </div>

                <strong>

                    Catalytic Converter

                </strong>

                <p>

                    V₂O₅ + approximately 450°C

                </p>

            </div>


            <div class="diagram-arrow">

                →

            </div>


            <div class="machine">

                <div class="machine-icon">

                    A

                </div>

                <strong>

                    Absorption Tower

                </strong>

                <p>

                    SO₃ → oleum → H₂SO₄

                </p>

            </div>

        </div>

    </div>

</section>


<!-- =====================================================
     EQUILIBRIUM
===================================================== -->

<section id="equilibrium" class="card-section">

    <div class="section-label">

        Interactive Chemistry

    </div>

    <h2>

        Chemical Equilibrium Simulator

    </h2>

    <p>

        The key equilibrium in the Contact Process is:

    </p>


    <div class="reaction">

        2SO₂(g) + O₂(g) ⇌ 2SO₃(g)

        <small>

            ΔH &lt; 0 — the forward reaction is exothermic

        </small>

    </div>


    <p>

        Use the controls to simulate disturbances to the equilibrium.
        The percentage shown is a simplified visualization for learning;
        it is not a calculation of an actual equilibrium constant.

    </p>


    <div class="simulator">

        <div id="simstatus"
             class="simulator-status">

            System is initially represented at equilibrium.

        </div>


        <div class="bar-container">

            <div class="bar-labels">

                <span>

                    Reactant side

                </span>

                <span>

                    Product side

                </span>

            </div>


            <div class="bar">

                <div id="so2bar"></div>

                <div id="so3bar"></div>

            </div>


            <div class="percentage">

                Approximate SO₃ indicator:

                <span id="percentage">

                    50%

                </span>

            </div>

        </div>


        <div class="controls">

            <button onclick="shift('addO2')">

                Add O₂

            </button>

            <button onclick="shift('removeO2')">

                Remove O₂

            </button>

            <button onclick="shift('removeSO3')">

                Remove SO₃

            </button>

            <button onclick="shift('addSO3')">

                Add SO₃

            </button>

            <button onclick="shift('increasePressure')">

                Increase Pressure

            </button>

            <button onclick="shift('decreasePressure')">

                Decrease Pressure

            </button>

            <button onclick="shift('heat')">

                Increase Temperature

            </button>

            <button onclick="shift('cool')">

                Decrease Temperature

            </button>

            <button onclick="resetSimulator()">

                Reset

            </button>

        </div>


        <div id="simresult"
             class="result">

            The system is currently at equilibrium.

        </div>

    </div>

</section>


<!-- =====================================================
     LE CHATELIER
===================================================== -->

<section id="lechatelier" class="card-section">

    <div class="section-label">

        Equilibrium theory

    </div>

    <h2>

        Le Chatelier's Principle

    </h2>

    <p>

        Le Chatelier's Principle states that when a system at equilibrium
        is disturbed, the system shifts in the direction that counteracts
        the disturbance.

    </p>


    <div class="factor">

        <h3>

            Temperature

        </h3>

        <p>

            The forward reaction is exothermic.

        </p>

        <button onclick="explain('temperature')">

            What happens?

        </button>

        <div id="temperature"
             class="factor-result">

        </div>

    </div>


    <div class="factor">

        <h3>

            Pressure

        </h3>

        <p>

            There are 3 moles of gaseous reactants and 2 moles of gaseous
            product.

        </p>

        <button onclick="explain('pressure')">

            What happens?

        </button>

        <div id="pressure"
             class="factor-result">

        </div>

    </div>


    <div class="factor">

        <h3>

            Concentration

        </h3>

        <p>

            Changing the concentration of reactants or products can
            shift equilibrium.

        </p>

        <button onclick="explain('concentration')">

            What happens?

        </button>

        <div id="concentration"
             class="factor-result">

        </div>

    </div>


    <div class="factor">

        <h3>

            Catalyst

        </h3>

        <p>

            V₂O₅ is used to increase the reaction rate.

        </p>

        <button onclick="explain('catalyst')">

            What happens?

        </button>

        <div id="catalyst"
             class="factor-result">

        </div>

    </div>

</section>


<!-- =====================================================
     INDUSTRIAL CONDITIONS
===================================================== -->

<section id="conditions"
         class="card-section">

    <div class="section-label">

        Industrial optimization

    </div>

    <h2>

        Industrial Conditions

    </h2>

    <p>

        Industrial chemistry is about finding a balance between yield,
        reaction rate, energy use, equipment cost, and safety.

    </p>


    <div class="table-wrapper">

        <table>

            <tr>

                <th>
                    Factor
                </th>

                <th>
                    Industrial Choice
                </th>

                <th>
                    Chemical Reason
                </th>

                <th>
                    Economic Reason
                </th>

            </tr>


            <tr>

                <td>
                    Temperature
                </td>

                <td>
                    Approximately 400–450°C
                </td>

                <td>

                    Lower temperature favors the exothermic forward
                    reaction, but very low temperatures make the reaction
                    too slow.

                </td>

                <td>

                    A compromise gives a practical production rate.

                </td>

            </tr>


            <tr>

                <td>
                    Catalyst
                </td>

                <td>
                    V₂O₅
                </td>

                <td>

                    Increases the rate of reaching equilibrium.

                </td>

                <td>

                    Allows useful production without requiring an
                    extremely high temperature.

                </td>

            </tr>


            <tr>

                <td>
                    Pressure
                </td>

                <td>
                    Relatively low or moderate
                </td>

                <td>

                    Higher pressure favors SO₃ because the product side
                    has fewer gas molecules.

                </td>

                <td>

                    Very high pressures require expensive equipment and
                    provide limited additional benefit.

                </td>

            </tr>


            <tr>

                <td>
                    Oxygen
                </td>

                <td>
                    Excess air
                </td>

                <td>

                    More oxygen can push equilibrium toward SO₃.

                </td>

                <td>

                    Air is an inexpensive source of oxygen.

                </td>

            </tr>

        </table>

    </div>

</section>


<!-- =====================================================
     CATALYST
===================================================== -->

<section class="card-section">

    <div class="section-label">

        Catalysis

    </div>

    <h2>

        Why is V₂O₅ Important?

    </h2>

    <p>

        Vanadium(V) oxide acts as a heterogeneous catalyst in the
        oxidation of sulfur dioxide.

    </p>


    <div class="reaction">

        2SO₂ + O₂ ⇌ 2SO₃

    </div>


    <div class="green-grid">

        <div class="green-card">

            <h3>

                What It Does

            </h3>

            <p>

                V₂O₅ provides a pathway with a lower activation energy,
                increasing the reaction rate.

            </p>

        </div>


        <div class="green-card">

            <h3>

                What It Does Not Do

            </h3>

            <p>

                A catalyst does not change the equilibrium constant or
                the final equilibrium composition.

            </p>

        </div>


        <div class="green-card">

            <h3>

                Why Industry Needs It

            </h3>

            <p>

                Without a catalyst, the reaction would be too slow for
                efficient industrial production.

            </p>

        </div>

    </div>

</section>


<!-- =====================================================
     GREEN CHEMISTRY
===================================================== -->

<section id="green"
         class="card-section">

    <div class="section-label">

        Sustainability

    </div>

    <h2>

        Green Chemistry and Sustainability

    </h2>

    <p>

        The Contact Process is highly useful, but modern chemical
        manufacturing must also consider energy efficiency, emissions,
        resource use, waste, and environmental protection.

    </p>


    <div class="green-grid">


        <div class="green-card">

            <h3>

                Reduce Waste

            </h3>

            <p>

                Optimizing conversion and recycling process streams can
                reduce material losses.

            </p>

        </div>


        <div class="green-card">

            <h3>

                Recover Energy

            </h3>

            <p>

                The process releases heat. Industrial plants can recover
                useful heat rather than allowing it to be wasted.

            </p>

        </div>


        <div class="green-card">

            <h3>

                Efficient Catalysts

            </h3>

            <p>

                Catalysis allows the oxidation reaction to proceed at
                commercially practical rates.

            </p>

        </div>


        <div class="green-card">

            <h3>

                Control Emissions

            </h3>

            <p>

                Effective gas cleaning and absorption systems reduce the
                release of sulfur-containing pollutants.

            </p>

        </div>


        <div class="green-card">

            <h3>

                Efficient Resources

            </h3>

            <p>

                Better process control reduces unnecessary consumption
                of raw materials, water, and energy.

            </p>

        </div>


        <div class="green-card">

            <h3>

                Optimize Conditions

            </h3>

            <p>

                Industrial conditions balance yield, rate, energy,
                equipment requirements, and operating cost.

            </p>

        </div>

    </div>


    <div class="green-summary">

        <h3>

            Why Does Green Chemistry Matter?

        </h3>

        <p>

            Sustainable industrial chemistry aims to produce useful
            chemicals efficiently while reducing unnecessary waste,
            energy consumption, and environmental impact.

        </p>

    </div>

</section>


<!-- =====================================================
     APPLICATIONS
===================================================== -->

<section id="applications"
         class="card-section">

    <div class="section-label">

        Real-world importance

    </div>

    <h2>

        What is Sulfuric Acid Used For?

    </h2>

    <p>

        Sulfuric acid is an important industrial chemical with many
        applications.

    </p>


    <div class="application-grid">


        <div class="application">

            <div class="application-icon">

                F

            </div>

            <h3>

                Fertilizer Production

            </h3>

            <p>

                Sulfuric acid is important in the manufacture of
                phosphate fertilizers and other agricultural chemicals.

            </p>

        </div>


        <div class="application">

            <div class="application-icon">

                B

            </div>

            <h3>

                Lead-Acid Batteries

            </h3>

            <p>

                Sulfuric acid acts as the electrolyte in conventional
                lead-acid batteries.

            </p>

        </div>


        <div class="application">

            <div class="application-icon">

                C

            </div>

            <h3>

                Chemical Manufacturing

            </h3>

            <p>

                It is used in many chemical manufacturing and processing
                operations.

            </p>

        </div>


        <div class="application">

            <div class="application-icon">

                P

            </div>

            <h3>

                Petroleum Processing

            </h3>

            <p>

                Sulfuric acid is used in certain petroleum refining
                processes.

            </p>

        </div>


        <div class="application">

            <div class="application-icon">

                D

            </div>

            <h3>

                Dyes and Pigments

            </h3>

            <p>

                It is used in chemical processes involved in producing
                dyes, pigments, and other industrial materials.

            </p>

        </div>


        <div class="application">

            <div class="application-icon">

                I

            </div>

            <h3>

                Industrial Chemicals

            </h3>

            <p>

                Sulfuric acid is used in the production of many
                industrial chemicals and intermediates.

            </p>

        </div>

    </div>

</section>


<!-- =====================================================
     QUIZ
===================================================== -->

<section id="quiz"
         class="card-section">

    <div class="section-label">

        Knowledge Check

    </div>

    <h2>

        Test Your Knowledge

    </h2>

    <p>

        Answer all 8 questions to see how well you understand the
        Contact Process.

    </p>


    <div class="progress-wrapper">

        <div id="quizProgress"></div>

    </div>


    <div class="quiz-question">

        <h3>

            1. What is the main industrial product of the Contact Process?

        </h3>

        <button onclick="checkAnswer(this, 1, false)">

            Sulfur dioxide

        </button>

        <button onclick="checkAnswer(this, 1, true)">

            Sulfuric acid

        </button>

        <button onclick="checkAnswer(this, 1, false)">

            Oxygen

        </button>

        <div class="explanation">

            The Contact Process is used to manufacture sulfuric acid,
            H₂SO₄.

        </div>

    </div>


    <div class="quiz-question">

        <h3>

            2. Which catalyst is commonly used in Stage 2?

        </h3>

        <button onclick="checkAnswer(this, 2, false)">

            Iron

        </button>

        <button onclick="checkAnswer(this, 2, true)">

            Vanadium(V) oxide

        </button>

        <button onclick="checkAnswer(this, 2, false)">

            Copper

        </button>

        <div class="explanation">

            V₂O₅ is used as the catalyst for the oxidation of SO₂ to SO₃.

        </div>

    </div>


    <div class="quiz-question">

        <h3>

            3. What happens when pressure increases?

        </h3>

        <button onclick="checkAnswer(this, 3, true)">

            Equilibrium shifts toward SO₃

        </button>

        <button onclick="checkAnswer(this, 3, false)">

            Equilibrium shifts toward SO₂

        </button>

        <button onclick="checkAnswer(this, 3, false)">

            The equilibrium constant becomes zero

        </button>

        <div class="explanation">

            There are 3 moles of gaseous reactants and 2 moles of gaseous
            products, so increased pressure favors the side with fewer
            gas molecules.

        </div>

    </div>


    <div class="quiz-question">

        <h3>

            4. What is the main purpose of V₂O₅?

        </h3>

        <button onclick="checkAnswer(this, 4, false)">

            Increase the equilibrium yield

        </button>

        <button onclick="checkAnswer(this, 4, true)">

            Increase the rate of reaching equilibrium

        </button>

        <button onclick="checkAnswer(this, 4, false)">

            Change the equilibrium constant

        </button>

        <div class="explanation">

            A catalyst changes the reaction rate but does not change the
            equilibrium position.

        </div>

    </div>


    <div class="quiz-question">

        <h3>

            5. Why is a very low temperature not used?

        </h3>

        <button onclick="checkAnswer(this, 5, false)">

            It stops oxygen from existing

        </button>

        <button onclick="checkAnswer(this, 5, true)">

            The reaction would be too slow

        </button>

        <button onclick="checkAnswer(this, 5, false)">

            It destroys sulfur dioxide

        </button>

        <div class="explanation">

            Because the forward reaction is exothermic, lower temperature
            favors SO₃, but the reaction rate becomes too slow.

        </div>

    </div>


    <div class="quiz-question">

        <h3>

            6. What happens if SO₃ is removed?

        </h3>

        <button onclick="checkAnswer(this, 6, true)">

            Equilibrium shifts right to replace SO₃

        </button>

        <button onclick="checkAnswer(this, 6, false)">

            Equilibrium shifts left

        </button>

        <button onclick="checkAnswer(this, 6, false)">

            The reaction stops permanently

        </button>

        <div class="explanation">

            Removing a product causes the equilibrium system to shift
            toward the products to oppose the disturbance.

        </div>

    </div>


    <div class="quiz-question">

        <h3>

            7. Why is SO₃ absorbed into concentrated sulfuric acid?

        </h3>

        <button onclick="checkAnswer(this, 7, false)">

            To turn SO₃ into oxygen

        </button>

        <button onclick="checkAnswer(this, 7, true)">

            To form oleum in a controllable way

        </button>

        <button onclick="checkAnswer(this, 7, false)">

            To remove all sulfur from the system

        </button>

        <div class="explanation">

            SO₃ reacts with concentrated sulfuric acid to form oleum,
            which can then be diluted to produce sulfuric acid.

        </div>

    </div>


    <div class="quiz-question">

        <h3>

            8. Which statement about a catalyst is correct?

        </h3>

        <button onclick="checkAnswer(this, 8, false)">

            It changes ΔH of the reaction

        </button>

        <button onclick="checkAnswer(this, 8, false)">

            It changes the equilibrium constant

        </button>

        <button onclick="checkAnswer(this, 8, true)">

            It lowers activation energy and speeds up the reaction

        </button>

        <div class="explanation">

            A catalyst provides an alternative pathway with lower
            activation energy.

        </div>

    </div>


    <div id="quizResult"
         class="quiz-result">

        Answer the questions!

    </div>


    <button id="retakeButton"
            class="retake-button"
            onclick="resetQuiz()">

        Retake Quiz

    </button>

</section>


<!-- =====================================================
     REFERENCES
===================================================== -->

<section id="references"
         class="card-section references">

    <div class="section-label">

        Sources

    </div>

    <h2>

        References

    </h2>

    <p>

        The following sources provide information about the Contact
        Process, sulfuric acid production, chemical equilibrium,
        and industrial chemistry.

    </p>


    <ul>

        <li>

            <a href="https://www.chemguide.co.uk/physical/equilibria/contact.html"
               target="_blank"
               rel="noopener noreferrer">

                Chemguide — The Contact Process

            </a>

        </li>


        <li>

            <a href="https://edu.rsc.org/"
               target="_blank"
               rel="noopener noreferrer">

                Royal Society of Chemistry — Educational Resources

            </a>

        </li>


        <li>

            <a href="https://www.britannica.com/science/contact-process"
               target="_blank"
               rel="noopener noreferrer">

                Encyclopaedia Britannica — Contact Process

            </a>

        </li>


        <li>

            <a href="https://commons.wikimedia.org/wiki/Main_Page"
               target="_blank"
               rel="noopener noreferrer">

                Wikimedia Commons — Image Repository

            </a>

        </li>

    </ul>


    <div class="reference-note">

        <strong>Image note:</strong>

        The hero background uses an externally hosted industrial
        sulfuric-acid-plant image. Check the image's individual
        Wikimedia Commons license and attribution requirements before
        submitting the website.

    </div>

</section>


</div>


<!-- =====================================================
     FOOTER
===================================================== -->

<footer>

    <p>

        <strong>
            Contact Process — Interactive Chemistry Website
        </strong>

    </p>

    <p>

        Author: Noel Vince G. Baladhay — Grade 12 — Quarks

    </p>

    <p>

        Chemical Equilibrium • Le Chatelier's Principle •
        Industrial Chemistry • Green Chemistry

    </p>

</footer>


<!-- =====================================================
     BACK TO TOP
===================================================== -->

<button id="topButton"
        onclick="window.scrollTo({top: 0, behavior: 'smooth'})">

    ↑

</button>


<script>

/* =========================================================
   PROCESS STAGES
========================================================= */

function showStep(step, element) {

    const details =
        document.getElementById("step" + step);

    const isAlreadyOpen =
        details.classList.contains("show");


    document.querySelectorAll(".details")
        .forEach(function(box) {

            box.classList.remove("show");

        });


    document.querySelectorAll(".process-card")
        .forEach(function(card) {

            card.classList.remove("active");

        });


    if (!isAlreadyOpen) {

        details.classList.add("show");

        element.classList.add("active");

    }

}


/* =========================================================
   EQUILIBRIUM SIMULATOR
========================================================= */

let percentage = 50;


function updateSimulator() {

    document.getElementById("so3bar")
        .style.width =
        percentage + "%";


    document.getElementById("so2bar")
        .style.width =
        (100 - percentage) + "%";


    document.getElementById("percentage")
        .innerHTML =
        percentage + "%";

}


function shift(action) {

    let message = "";


    if (action === "addO2") {

        percentage += 8;

        if (percentage > 90) {
            percentage = 90;
        }

        message =
            "Adding O₂ increases the reactant concentration. " +
            "The equilibrium shifts RIGHT, producing more SO₃.";

    }


    else if (action === "removeO2") {

        percentage -= 8;

        if (percentage < 10) {
            percentage = 10;
        }

        message =
            "Removing O₂ causes the equilibrium to shift LEFT " +
            "to replace some of the removed oxygen.";

    }


    else if (action === "removeSO3") {

        percentage += 8;

        if (percentage > 90) {
            percentage = 90;
        }

        message =
            "Removing SO₃ causes the equilibrium to shift RIGHT " +
            "to replace the removed product.";

    }


    else if (action === "addSO3") {

        percentage -= 8;

        if (percentage < 10) {
            percentage = 10;
        }

        message =
            "Adding SO₃ causes the equilibrium to shift LEFT " +
            "to consume some of the added product.";

    }


    else if (action === "increasePressure") {

        percentage += 10;

        if (percentage > 90) {
            percentage = 90;
        }

        message =
            "Increasing pressure favors the side with fewer gas " +
            "molecules. The equilibrium shifts RIGHT toward SO₃.";

    }


    else if (action === "decreasePressure") {

        percentage -= 10;

        if (percentage < 10) {
            percentage = 10;
        }

        message =
            "Decreasing pressure favors the side with more gas " +
            "molecules. The equilibrium shifts LEFT toward SO₂ and O₂.";

    }


    else if (action === "heat") {

        percentage -= 10;

        if (percentage < 10) {
            percentage = 10;
        }

        message =
            "The forward reaction is exothermic. Increasing temperature " +
            "shifts equilibrium LEFT, away from the added heat.";

    }


    else if (action === "cool") {

        percentage += 10;

        if (percentage > 90) {
            percentage = 90;
        }

        message =
            "Cooling favors the exothermic forward reaction, so equilibrium " +
            "shifts RIGHT toward SO₃.";

    }


    updateSimulator();


    document.getElementById("simresult")
        .innerHTML =
        message;

}


function resetSimulator() {

    percentage = 50;

    updateSimulator();

    document.getElementById("simresult")
        .innerHTML =
        "The system has been reset to its initial simplified equilibrium.";

}


/* =========================================================
   LE CHATELIER
========================================================= */

function explain(type) {

    let message = "";


    if (type === "temperature") {

        message =
            "The forward reaction is exothermic. " +
            "Increasing temperature shifts equilibrium LEFT, while " +
            "decreasing temperature favors SO₃. However, industry " +
            "uses around 400–450°C as a compromise because very low " +
            "temperatures make the reaction too slow.";

    }


    if (type === "pressure") {

        message =
            "There are 3 moles of gas on the left and 2 moles on the right. " +
            "Increasing pressure therefore shifts equilibrium RIGHT. " +
            "However, very high pressure is not economically worthwhile.";

    }


    if (type === "concentration") {

        message =
            "Adding a reactant shifts equilibrium toward products. " +
            "Adding SO₂ or O₂ favors SO₃ formation. Removing SO₃ also " +
            "causes the equilibrium to shift RIGHT.";

    }


    if (type === "catalyst") {

        message =
            "V₂O₅ increases the rate at which equilibrium is reached. " +
            "It does NOT shift equilibrium, change the equilibrium constant, " +
            "or increase the final equilibrium yield.";

    }


    const element =
        document.getElementById(type);


    element.innerHTML =
        message;


    element.classList.add("show");

}


/* =========================================================
   QUIZ
========================================================= */

let score = 0;

let answeredQuestions = 0;

let answered = {};

const totalQuestions = 8;


function checkAnswer(button, question, correct) {

    if (answered[question]) {

        return;

    }


    answered[question] = true;

    answeredQuestions++;


    const questionBox =
        button.parentElement;


    const buttons =
        questionBox.querySelectorAll("button");


    buttons.forEach(function(btn) {

        btn.disabled = true;

    });


    if (correct) {

        button.classList.add("correct");

        score++;

    }


    else {

        button.classList.add("wrong");


        buttons.forEach(function(btn) {

            const onclickCode =
                btn.getAttribute("onclick") || "";


            if (onclickCode.includes(", true)")) {

                btn.classList.add("correct");

            }

        });

    }


    const explanation =
        questionBox.querySelector(".explanation");


    explanation.classList.add("show");


    const progress =
        (answeredQuestions / totalQuestions) * 100;


    document.getElementById("quizProgress")
        .style.width =
        progress + "%";


    const result =
        document.getElementById("quizResult");


    if (answeredQuestions < totalQuestions) {

        result.innerHTML =
            "Score: " +
            score +
            "/" +
            totalQuestions +
            " — " +
            answeredQuestions +
            "/" +
            totalQuestions +
            " questions answered.";

    }


    else {

        let message = "";


        if (score === totalQuestions) {

            message =
                "Perfect score! Excellent work!";

        }


        else if (score >= 6) {

            message =
                "Great job! You understand the Contact Process well.";

        }


        else if (score >= 4) {

            message =
                "Good effort! Review the equilibrium section and try again.";

        }


        else {

            message =
                "Keep studying! Review the stages and Le Chatelier's Principle.";

        }


        result.innerHTML =
            message +
            "<br><br>" +
            "Final score: " +
            score +
            "/" +
            totalQuestions;


        document.getElementById("retakeButton")
            .style.display =
            "block";

    }

}


/* =========================================================
   RESET QUIZ
========================================================= */

function resetQuiz() {

    score = 0;

    answeredQuestions = 0;

    answered = {};


    document.querySelectorAll(".quiz-question button")
        .forEach(function(button) {

            button.disabled = false;

            button.classList.remove(
                "correct",
                "wrong"
            );

        });


    document.querySelectorAll(".explanation")
        .forEach(function(explanation) {

            explanation.classList.remove("show");

        });


    document.getElementById("quizProgress")
        .style.width =
        "0%";


    document.getElementById("quizResult")
        .innerHTML =
        "Answer the questions!";


    document.getElementById("retakeButton")
        .style.display =
        "none";

}


/* =========================================================
   BACK TO TOP
========================================================= */

window.addEventListener("scroll", function() {

    const button =
        document.getElementById("topButton");


    if (window.scrollY > 500) {

        button.style.display =
            "block";

    }

    else {

        button.style.display =
            "none";

    }

});


/* =========================================================
   SCROLL REVEAL
========================================================= */

const observer =
    new IntersectionObserver(

        function(entries) {

            entries.forEach(function(entry) {

                if (entry.isIntersecting) {

                    entry.target.style.opacity =
                        "1";

                    entry.target.style.transform =
                        "translateY(0)";

                }

            });

        },

        {
            threshold: 0.08
        }

    );


document.querySelectorAll(".card-section")
    .forEach(function(section) {

        section.style.opacity =
            "0";

        section.style.transform =
            "translateY(20px)";

        section.style.transition =
            "opacity 0.7s ease, transform 0.7s ease";

        observer.observe(section);

    });


/* =========================================================
   INITIALIZE
========================================================= */

updateSimulator();

</script>

</body>

</html>
"""


@app.route("/")
def home():
    return render_template_string(html)


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )