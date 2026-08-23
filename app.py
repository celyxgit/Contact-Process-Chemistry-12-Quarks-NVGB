from flask import Flask, render_template_string

app = Flask(__name__)

html = """
<!DOCTYPE html>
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

.hero {
    min-height: 80vh;
    display: flex;
    justify-content: center;
    align-items: center;
    text-align: center;
    color: white;
    background: linear-gradient(135deg, #263238, #546e7a);
    padding: 40px 20px;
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
    border: 2px solid transparent;
}

.process-card:hover {
    transform: translateY(-8px);
}

.process-card.active {
    background: #d9f2ef;
    border-color: #00897b;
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

.reaction {
    text-align: center;
    padding: 25px;
    margin: 25px 0;
    background: #eceff1;
    border-radius: 15px;
    font-size: 25px;
    font-weight: bold;
    overflow-x: auto;
}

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
    flex-wrap: wrap;
    justify-content: center;
    gap: 10px;
    margin-top: 20px;
}

.controls button,
.factor button {
    padding: 12px 18px;
    border: none;
    border-radius: 8px;
    background: #455a64;
    color: white;
    cursor: pointer;
}

.controls button:hover,
.factor button:hover {
    background: #00897b;
}

.result {
    margin-top: 20px;
    padding: 20px;
    background: #e0f2f1;
    border-radius: 10px;
    font-weight: bold;
}

.factor {
    margin: 15px 0;
    padding: 20px;
    border-radius: 12px;
    background: #f5f5f5;
}

.factor-result {
    margin-top: 10px;
    font-weight: bold;
}

.quiz-question {
    margin-bottom: 30px;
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
    font-size: 16px;
}

.quiz-question button:hover:not(:disabled) {
    background: #b2dfdb;
}

.quiz-question button.correct {
    background: #4caf50;
    color: white;
}

.quiz-question button.wrong {
    background: #f44336;
    color: white;
}

.quiz-question button:disabled {
    cursor: not-allowed;
    opacity: 0.9;
}

.quiz-result {
    margin-top: 25px;
    padding: 20px;
    text-align: center;
    font-size: 22px;
    font-weight: bold;
    background: #e0f2f1;
    border-radius: 10px;
}

.retake-button {
    display: none;
    margin: 20px auto 0;
    padding: 12px 20px;
    border: none;
    border-radius: 8px;
    background: #00897b;
    color: white;
    cursor: pointer;
    font-weight: bold;
}

.references a {
    color: #00796b;
}

.references li {
    margin: 10px 0;
}

footer {
    text-align: center;
    padding: 30px;
    background: #263238;
    color: white;
}

.table-wrapper {
    overflow-x: auto;
}

table {
    width: 100%;
    border-collapse: collapse;
    min-width: 600px;
}

th {
    padding: 12px;
    background: #455a64;
    color: white;
}

td {
    padding: 12px;
    border: 1px solid #ddd;
}

@media (max-width: 700px) {
    .hero {
        min-height: 70vh;
    }

    .hero h1 {
        font-size: 40px;
    }

    .hero p {
        font-size: 17px;
    }

    .container {
        padding: 25px 12px;
    }

    section {
        padding: 25px 18px;
    }

    .process {
        grid-template-columns: 1fr;
    }

    nav a {
        display: inline-block;
        margin: 5px 7px;
        font-size: 14px;
    }

    .reaction {
        font-size: 18px;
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
}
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
    box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
}

.green-card h3 {
    color: #00695c;
    margin-bottom: 10px;
}

.green-summary {
    margin-top: 30px;
    padding: 25px;
    background: #e0f2f1;
    border-radius: 15px;
    text-align: center;
}

.green-summary h3 {
    color: #00695c;
    margin-bottom: 10px;
}

@media (max-width: 700px) {
    .green-grid {
        grid-template-columns: 1fr;
    }

    .green-card {
        padding: 20px;
    }
}

</style>
</head>

<body>

<nav>
    <a href="#about">About</a>
    <a href="#process">Process</a>
    <a href="#equilibrium">Equilibrium</a>
    <a href="#lechatelier">Le Chatelier</a>
    <a href="#green-chemistry">Green Chemistry</a>
    <a href="#quiz">Quiz</a>
</nav>

<header class="hero">
    <div>
        <h1>The Contact Process</h1>
        <p>An Interactive Exploration of Industrial Chemical Equilibrium</p>
        <a href="#process" class="button">Explore the Process</a>
    </div>
</header>

<div class="container">

<section id="about">
    <h2>What is the Contact Process?</h2>
    <p>
        The Contact Process is the industrial method used to manufacture
        <strong>sulfuric acid (H₂SO₄)</strong>.
    </p>
    <p style="margin-top:15px;">
        Sulfuric acid is widely used in fertilizer production, batteries,
        detergents, dyes, petroleum refining, and many other industries.
    </p>
    <div class="reaction">Sulfur → SO₂ → SO₃ → H₂SO₄</div>
</section>

<section id="process">
    <h2>Interactive Process</h2>
    <p>Click a stage to open it. Click the same stage again to close it.</p>

    <div class="process">
        <div class="process-card" onclick="showStep(1, this)">
            <h3> Stage 1</h3>
            <h3>Producing SO₂</h3>
            <p>Burning sulfur</p>
        </div>

        <div class="process-card" onclick="showStep(2, this)">
            <h3> Stage 2</h3>
            <h3>Producing SO₃</h3>
            <p>Equilibrium reaction</p>
        </div>

        <div class="process-card" onclick="showStep(3, this)">
            <h3> Stage 3</h3>
            <h3>Producing H₂SO₄</h3>
            <p>Absorption and dilution</p>
        </div>
    </div>

    <div id="step1" class="details">
        <h3>Stage 1 — Formation of Sulfur Dioxide</h3>
        <p>Sulfur is burned in oxygen to produce sulfur dioxide.</p>
        <div class="reaction">S + O₂ → SO₂</div>
    </div>

    <div id="step2" class="details">
        <h3>Stage 2 — Formation of Sulfur Trioxide</h3>
        <p>Sulfur dioxide reacts with oxygen in a reversible equilibrium reaction.</p>
        <div class="reaction">2SO₂ + O₂ ⇌ 2SO₃</div>
        <p>
            Vanadium(V) oxide (V₂O₅) is used as a catalyst.
            The industrial temperature is approximately 450°C.
        </p>
    </div>

    <div id="step3" class="details">
        <h3>Stage 3 — Formation of Sulfuric Acid</h3>
        <p>SO₃ is absorbed into concentrated sulfuric acid to form oleum.</p>
        <div class="reaction">SO₃ + H₂SO₄ → H₂S₂O₇</div>
        <p>The oleum is then diluted with water.</p>
        <div class="reaction">H₂S₂O₇ + H₂O → 2H₂SO₄</div>
    </div>
</section>

<section id="equilibrium">
    <h2> Equilibrium Simulator</h2>
    <p>The key equilibrium reaction is:</p>
    <div class="reaction">2SO₂(g) + O₂(g) ⇌ 2SO₃(g)</div>
    <p>Use the controls below to see how changing conditions affects equilibrium.</p>

    <div class="simulator">
        <div class="bar-container">
            <p><strong>Reactants → Products</strong></p>
            <div class="bar">
                <div id="so2bar"></div>
                <div id="so3bar"></div>
            </div>
            <p>SO₃ production: <span id="percentage">50%</span></p>
        </div>

        <div class="controls">
            <button onclick="shift('right')">Add O₂</button>
            <button onclick="shift('left')">Remove O₂</button>
            <button onclick="shift('right')">Remove SO₃</button>
            <button onclick="shift('left')">Add SO₃</button>
        </div>

        <div id="simresult" class="result">
            The system is currently at equilibrium.
        </div>
    </div>
</section>

<section id="lechatelier">
    <h2> Le Chatelier's Principle</h2>
    <p>
        Le Chatelier's Principle states that when a system at equilibrium
        experiences a change, the system shifts in a direction that
        counteracts that change.
    </p>

    <div class="factor">
        <h3> Temperature</h3>
        <p>The forward reaction is exothermic.</p>
        <button onclick="explain('temperature')">What happens?</button>
        <div id="temperature" class="factor-result"></div>
    </div>

    <div class="factor">
        <h3> Pressure</h3>
        <p>There are 3 moles of gas on the reactant side and 2 moles on the product side.</p>
        <button onclick="explain('pressure')">What happens?</button>
        <div id="pressure" class="factor-result"></div>
    </div>

    <div class="factor">
        <h3> Concentration</h3>
        <p>Changing the concentration of a reactant or product affects the equilibrium position.</p>
        <button onclick="explain('concentration')">What happens?</button>
        <div id="concentration" class="factor-result"></div>
    </div>

    <div class="factor">
        <h3> Catalyst</h3>
        <p>V₂O₅ is used as a catalyst.</p>
        <button onclick="explain('catalyst')">What happens?</button>
        <div id="catalyst" class="factor-result"></div>
    </div>
</section>

<section>
    <h2> Industrial Conditions</h2>
    <div class="table-wrapper">
        <table>
            <tr>
                <th>Factor</th>
                <th>Industrial Choice</th>
                <th>Reason</th>
            </tr>
            <tr>
                <td>Temperature</td>
                <td>≈ 450°C</td>
                <td>Balances reaction rate and product yield.</td>
            </tr>
            <tr>
                <td>Catalyst</td>
                <td>V₂O₅</td>
                <td>Increases reaction rate.</td>
            </tr>
            <tr>
                <td>Pressure</td>
                <td>Moderate pressure</td>
                <td>Improves SO₃ formation without excessive cost.</td>
            </tr>
        </table>
    </div>
</section>

<section id="green-chemistry">
    <h2> Green Chemistry & Sustainability</h2>

    <p>
        The Contact Process is essential for producing sulfuric acid, but
        industrial chemical production must also consider energy use,
        emissions, waste, and environmental protection.
    </p>

    <div class="green-grid">

        <div class="green-card">
            <h3> Reduce Waste</h3>
            <p>
                The process can be optimized to maximize sulfuric acid
                production and minimize unwanted waste products.
            </p>
        </div>

        <div class="green-card">
            <h3> Recover Energy</h3>
            <p>
                The Contact Process releases heat. Recovering and reusing
                waste heat can improve energy efficiency and reduce the
                amount of additional energy required.
            </p>
        </div>

        <div class="green-card">
            <h3> Efficient Catalysts</h3>
            <p>
                Vanadium(V) oxide (V₂O₅) helps the reaction reach equilibrium
                faster, allowing industrial production to operate at a
                practical temperature.
            </p>
        </div>

        <div class="green-card">
            <h3> Reduce Air Pollution</h3>
            <p>
                Careful control and treatment of sulfur-containing emissions
                can reduce the release of sulfur dioxide, which contributes
                to air pollution and acid rain.
            </p>
        </div>

        <div class="green-card">
            <h3> Efficient Resource Use</h3>
            <p>
                Recycling materials and improving process efficiency can
                reduce the consumption of raw materials and other resources.
            </p>
        </div>

        <div class="green-card">
            <h3>⚡ Optimize Conditions</h3>
            <p>
                Industrial conditions are selected to balance reaction rate,
                product yield, energy use, and operating costs rather than
                simply maximizing one factor.
            </p>
        </div>

    </div>

    <div class="green-summary">
        <h3> Why Does This Matter?</h3>
        <p>
            Applying Green Chemistry principles helps make sulfuric acid
            production more efficient while reducing waste, energy
            consumption, and environmental impact.
        </p>
    </div>
</section>

<section id="quiz">
    <h2>Test Your Knowledge</h2>

    <div class="quiz-question">
        <h3>1. What is the main product of the Contact Process?</h3>
        <button onclick="checkAnswer(this, 1, false)">Sulfur dioxide</button>
        <button onclick="checkAnswer(this, 1, true)">Sulfuric acid</button>
        <button onclick="checkAnswer(this, 1, false)">Oxygen</button>
    </div>

    <div class="quiz-question">
        <h3>2. Which catalyst is commonly used?</h3>
        <button onclick="checkAnswer(this, 2, false)">Iron</button>
        <button onclick="checkAnswer(this, 2, true)">Vanadium(V) oxide</button>
        <button onclick="checkAnswer(this, 2, false)">Copper</button>
    </div>

    <div class="quiz-question">
        <h3>3. What happens when pressure increases?</h3>
        <button onclick="checkAnswer(this, 3, true)">Equilibrium shifts toward SO₃</button>
        <button onclick="checkAnswer(this, 3, false)">Equilibrium shifts toward SO₂</button>
        <button onclick="checkAnswer(this, 3, false)">Nothing happens</button>
    </div>

    <div class="quiz-question">
        <h3>4. What is the purpose of the V₂O₅ catalyst?</h3>
        <button onclick="checkAnswer(this, 4, false)">Increase the amount of SO₃ at equilibrium</button>
        <button onclick="checkAnswer(this, 4, true)">Increase the rate of reaching equilibrium</button>
        <button onclick="checkAnswer(this, 4, false)">Change the equilibrium constant</button>
    </div>

    <div class="quiz-question">
        <h3>5. Why isn't a low temperature used in the Contact Process?</h3>
        <button onclick="checkAnswer(this, 5, false)">It prevents sulfur from reacting with oxygen</button>
        <button onclick="checkAnswer(this, 5, true)">The reaction would be too slow</button>
        <button onclick="checkAnswer(this, 5, false)">It would destroy the catalyst</button>
    </div>

    <div id="quizResult" class="quiz-result">Answer the questions!</div>
    <button id="retakeButton" class="retake-button" onclick="resetQuiz()"> Retake Quiz</button>
</section>

<section class="references">
    <h2>📚 References</h2>
    <ul>
        <li>
            <a href="https://www.britannica.com/science/contact-process" target="_blank">
                Encyclopaedia Britannica — Contact Process
            </a>
        </li>
        <li>
            <a href="https://www.chemguide.co.uk/physical/equilibria/contact.html" target="_blank">
                Chemguide — The Contact Process
            </a>
        </li>
        <li>
            <a href="https://edu.rsc.org/resources/the-contact-process/4014.article" target="_blank">
                Royal Society of Chemistry — The Contact Process
            </a>
        </li>
    </ul>
</section>

</div>

<footer>
    <p>Contact Process — Interactive Chemistry Website</p>
    <p>Author: Noel Vince G. Baladhay - Grade 12 - Quarks</p>
    <p>Chemical Equilibrium • Le Chatelier's Principle • Industrial Chemistry</p>
</footer>

<script>
/* PROCESS STAGES */
function showStep(step, element) {
    const details = document.getElementById("step" + step);
    const isAlreadyOpen = details.classList.contains("show");

    document.querySelectorAll(".details").forEach(function(box) {
        box.classList.remove("show");
    });

    document.querySelectorAll(".process-card").forEach(function(card) {
        card.classList.remove("active");
    });

    if (!isAlreadyOpen) {
        details.classList.add("show");
        element.classList.add("active");
    }
}

/* EQUILIBRIUM SIMULATOR */
let percentage = 50;

function shift(direction) {
    if (direction === "right") {
        percentage += 10;
        if (percentage > 90) percentage = 90;

        document.getElementById("simresult").innerHTML =
            "⬅ The equilibrium shifts RIGHT, producing more SO₃.";
    } else {
        percentage -= 10;
        if (percentage < 10) percentage = 10;

        document.getElementById("simresult").innerHTML =
            "➡ The equilibrium shifts LEFT, producing more reactants.";
    }

    document.getElementById("so3bar").style.width = percentage + "%";
    document.getElementById("so2bar").style.width = (100 - percentage) + "%";
    document.getElementById("percentage").innerHTML = percentage + "%";
}

/* LE CHATELIER */
function explain(type) {
    let message = "";

    if (type === "temperature") {
        message =
            "Because the forward reaction is exothermic, decreasing temperature favors SO₃ formation. Industry uses about 450°C as a compromise between yield and reaction rate.";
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

    document.getElementById(type).innerHTML = message;
}

/* QUIZ */
let score = 0;
let answeredQuestions = 0;
let answered = {};

function checkAnswer(button, question, correct) {
    if (answered[question]) {
        return;
    }

    answered[question] = true;
    answeredQuestions++;

    const questionBox = button.parentElement;
    const buttons = questionBox.querySelectorAll("button");

    buttons.forEach(function(btn) {
        btn.disabled = true;
    });

    if (correct) {
        button.classList.add("correct");
        score++;
    } else {
        button.classList.add("wrong");

        buttons.forEach(function(btn) {
            const onclickCode = btn.getAttribute("onclick") || "";

            if (onclickCode.includes(", true)")) {
                btn.classList.add("correct");
            }
        });
    }

    const result = document.getElementById("quizResult");

    if (answeredQuestions < 5) {
        result.innerHTML =
            "Score: " + score + "/5 — " +
            answeredQuestions + "/5 questions answered.";
    } else {
        result.innerHTML =
            " Quiz Complete! Your final score is " +
            score + "/5.";

        document.getElementById("retakeButton").style.display = "block";
    }
}

function resetQuiz() {
    score = 0;
    answeredQuestions = 0;
    answered = {};

    document.querySelectorAll(".quiz-question button").forEach(function(button) {
        button.disabled = false;
        button.classList.remove("correct", "wrong");
    });

    document.getElementById("quizResult").innerHTML =
        "Answer the questions!";

    document.getElementById("retakeButton").style.display = "none";
}
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)