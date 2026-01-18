const helpBtn = document.getElementById('help-btn');
const secretContainer = document.getElementById('secret-container');
const runawayBtn = document.getElementById('runaway-btn');
const form = document.querySelector('.funny-form');

helpBtn.addEventListener('click', () => {
    secretContainer.style.display = 'block';
    runawayBtn.style.left = '35%';
    runawayBtn.style.top = 'auto';
});

runawayBtn.addEventListener('mouseover', function() {
    const rect = form.getBoundingClientRect();

    const x = Math.random() * (rect.width - this.clientWidth);
    const y = Math.random() * (rect.height - this.clientHeight);

    this.style.position = 'fixed';
    this.style.left = x + 'px';
    this.style.top = y + 'px';
});

runawayBtn.addEventListener('click', () => {
    alert("Ого! У тебя отличная реакция!");
});

