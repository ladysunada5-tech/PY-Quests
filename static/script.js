let questions = [];
let currentIdx = 0;
let score = 0;

const startBtn = document.getElementById('start-btn');
const startScreen = document.getElementById('start-screen');
const quizScreen = document.getElementById('quiz-screen');
const resultScreen = document.getElementById('result-screen');
const optionsContainer = document.getElementById('options-container');

// Fetch questions from Flask API
async function loadQuestions() {
    const response = await fetch('/api/questions');
    questions = await response.json();
}

startBtn.addEventListener('click', async () => {
    await loadQuestions();
    startScreen.classList.add('hidden');
    quizScreen.classList.remove('hidden');
    showQuestion();
});

function showQuestion() {
    const q = questions[currentIdx];
    document.getElementById('question-text').innerText = q.q;
    document.getElementById('q-num').innerText = currentIdx + 1;
    
    // Update Progress Bar
    const progress = ((currentIdx) / questions.length) * 100;
    document.getElementById('progress-bar').style.width = `${progress}%`;

    optionsContainer.innerHTML = '';
    q.options.forEach((opt, index) => {
        const btn = document.createElement('button');
        btn.classList.add('option-btn');
        btn.innerText = opt;
        btn.onclick = () => checkAnswer(index, btn);
        optionsContainer.appendChild(btn);
    });
}

function checkAnswer(selected, btn) {
    const correct = questions[currentIdx].a;
    const allBtns = optionsContainer.querySelectorAll('.option-btn');
    
    // Disable all buttons to prevent double-clicking
    allBtns.forEach(b => b.style.pointerEvents = 'none');

    if (selected === correct) {
        btn.classList.add('correct');
        score++;
    } else {
        btn.classList.add('incorrect');
        allBtns[correct].classList.add('correct');
    }

    setTimeout(() => {
        currentIdx++;
        if (currentIdx < questions.length) {
            showQuestion();
        } else {
            showResults();
        }
    }, 1200);
}

function showResults() {
    quizScreen.classList.add('hidden');
    resultScreen.classList.remove('hidden');
    document.getElementById('final-score').innerText = score;
    
    // Rank Logic
    let rank = "Novice";
    if (score === 15) rank = "Grandmaster";
    else if (score > 12) rank = "Senior Architect";
    else if (score > 8) rank = "Developer";
    
    document.getElementById('rank-text').innerText = `Rank: ${rank}`;
}