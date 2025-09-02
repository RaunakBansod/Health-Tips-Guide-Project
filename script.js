// Smooth scroll for nav links and highlight active section
const navLinks = document.querySelectorAll('.navbar-nav .nav-link');
const sections = ['hero', 'chatbot', 'blog', 'faqs'].map(id => document.getElementById(id));

navLinks.forEach(link => {
  link.addEventListener('click', function(e) {
    const href = link.getAttribute('href');
    if (href && href.startsWith('#')) {
      e.preventDefault();
      const target = document.querySelector(href);
      if (target) {
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    }
  });
});

window.addEventListener('scroll', function() {
  let scrollPos = window.scrollY + 80;
  let activeIdx = 0;
  sections.forEach((section, idx) => {
    if (section && section.offsetTop <= scrollPos) activeIdx = idx;
  });
  navLinks.forEach((link, idx) => {
    if (idx === activeIdx) link.classList.add('active');
    else link.classList.remove('active');
  });
});

// Dark/Light mode toggle
const themeToggle = document.getElementById('theme-toggle');
const themeIcon = document.getElementById('theme-icon');
function setTheme(mode) {
  if (mode === 'dark') {
    document.body.classList.add('dark-mode');
    themeIcon.classList.remove('fa-moon');
    themeIcon.classList.add('fa-sun');
    localStorage.setItem('theme', 'dark');
  } else {
    document.body.classList.remove('dark-mode');
    themeIcon.classList.remove('fa-sun');
    themeIcon.classList.add('fa-moon');
    localStorage.setItem('theme', 'light');
  }
}
const savedTheme = localStorage.getItem('theme');
if (savedTheme === 'dark') setTheme('dark');
else setTheme('light');
themeToggle.addEventListener('click', function() {
  setTheme(document.body.classList.contains('dark-mode') ? 'light' : 'dark');
});

// Chatbot AJAX
const chatForm = document.getElementById('chat-form');
const chatArea = document.getElementById('chat-area');
const userInput = document.getElementById('user-input');
const typingIndicator = document.getElementById('typing-indicator');

function addBubble(text, sender) {
  const bubble = document.createElement('div');
  bubble.className = 'chat-bubble ' + (sender === 'user' ? 'bubble-user ms-auto' : 'bubble-bot me-auto');
  bubble.innerText = text;
  chatArea.appendChild(bubble);
  chatArea.scrollTop = chatArea.scrollHeight;
}

if (chatForm) {
  chatForm.addEventListener('submit', async function(e) {
    e.preventDefault();
    const msg = userInput.value.trim();
    if (!msg) return;
    addBubble(msg, 'user');
    userInput.value = '';
    typingIndicator.style.display = 'flex';
    try {
      const res = await fetch('/chat', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({message: msg})
      });
  const data = await res.json();
  addBubble(data.reply || 'Sorry, I\'m facing technical issues right now.', 'bot');
    } catch {
      addBubble('Sorry, there was a problem connecting to the chatbot.', 'bot');
    }
    typingIndicator.style.display = 'none';
  });
}
