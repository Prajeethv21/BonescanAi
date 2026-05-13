/**
 * Loading Page Animations
 * Combines Shuffle Text Effect and CountUp Animation
 */

(function() {
  'use strict';

  const shuffleText = document.getElementById('shuffleText');
  const loadingBar = document.getElementById('loadingBar');
  const loadingMessage = document.getElementById('loadingMessage');
  const countUpElement = document.getElementById('countUp');
  
  const text = shuffleText.textContent;
  let progress = 0;
  let countValue = 0;

  // Loading messages
  const messages = [
    'Initializing System...',
    'Loading AI Models...',
    'Preparing Interface...',
    'Analyzing Data...',
    'Almost Ready...',
    'Finalizing...'
  ];

  // Shuffle characters set
  const chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@#$%&*';

  // Create shuffle effect with continuous shuffling
  function createShuffleEffect() {
    shuffleText.setAttribute('data-text', text);
    shuffleText.innerHTML = '';
    
    // Split text into individual characters
    const characters = text.split('');
    const spans = [];
    
    characters.forEach((char, index) => {
      const span = document.createElement('span');
      span.className = 'shuffle-char active';
      span.textContent = char === ' ' ? '\u00A0' : char;
      span.setAttribute('data-original', char);
      shuffleText.appendChild(span);
      spans.push(span);
    });

    let shuffleInterval;
    let isShuffling = false;

    // Continuous shuffle effect
    function startShuffling() {
      if (isShuffling) return;
      isShuffling = true;

      // Shuffle phase
      let iterations = 0;
      const maxIterations = 12;
      
      shuffleInterval = setInterval(() => {
        let allResolved = true;
        
        spans.forEach((span, i) => {
          const originalChar = characters[i];
          
          if (originalChar === ' ') return;
          
          // Each character resolves at different speed
          const threshold = iterations / maxIterations;
          const charResolvePoint = Math.random();
          
          if (charResolvePoint > threshold) {
            // Still shuffling
            span.textContent = chars[Math.floor(Math.random() * chars.length)];
            allResolved = false;
          } else {
            // Resolved to original
            span.textContent = originalChar;
          }
        });
        
        iterations++;
        
        if (iterations >= maxIterations || allResolved) {
          // Ensure all characters show original text
          spans.forEach((span, i) => {
            span.textContent = characters[i] === ' ' ? '\u00A0' : characters[i];
          });
          
          clearInterval(shuffleInterval);
          isShuffling = false;
          
          // Add quick glitch effect
          shuffleText.classList.add('glitch');
          setTimeout(() => {
            shuffleText.classList.remove('glitch');
          }, 200);
          
          // Schedule next shuffle
          setTimeout(() => {
            startShuffling();
          }, 2000 + Math.random() * 1500); // Random delay between 2-3.5s
        }
      }, 90);
    }

    // Start first shuffle after brief delay
    setTimeout(startShuffling, 300);
    
    // Store cleanup function
    shuffleText._stopShuffling = () => {
      clearInterval(shuffleInterval);
      isShuffling = false;
    };
  }

  // Count up animation
  function animateCountUp() {
    const duration = 3000; // 3 seconds
    const startTime = Date.now();
    const endValue = 100;

    function update() {
      const currentTime = Date.now();
      const elapsed = currentTime - startTime;
      const progressRatio = Math.min(elapsed / duration, 1);
      
      // Easing function (ease-out)
      const eased = 1 - Math.pow(1 - progressRatio, 3);
      countValue = Math.floor(eased * endValue);
      
      countUpElement.textContent = countValue;

      if (progressRatio < 1) {
        requestAnimationFrame(update);
      } else {
        countUpElement.textContent = '100';
        setTimeout(() => {
          redirectToHome();
        }, 500);
      }
    }

    update();
  }

  // Update progress bar and messages
  function updateProgress() {
    const duration = 3000; // 3 seconds total
    const intervalTime = 50; // Update every 50ms
    const increment = 100 / (duration / intervalTime);

    const interval = setInterval(() => {
      progress += increment;
      
      if (progress >= 100) {
        progress = 100;
        clearInterval(interval);
      }

      loadingBar.style.width = progress + '%';

      // Update loading message based on progress
      const messageIndex = Math.min(
        Math.floor((progress / 100) * messages.length),
        messages.length - 1
      );
      loadingMessage.textContent = messages[messageIndex];

    }, intervalTime);
  }

  // Redirect to home page
  function redirectToHome() {
    // Stop shuffling animation
    if (shuffleText._stopShuffling) {
      shuffleText._stopShuffling();
    }
    
    const container = document.querySelector('.loading-container');
    container.classList.add('fade-out');
    
    setTimeout(() => {
      window.location.href = '/home';
    }, 500);
  }

  // Initialize animations
  function init() {
    // Start shuffle effect
    createShuffleEffect();

    // Start progress bar after a short delay
    setTimeout(() => {
      updateProgress();
      animateCountUp();
    }, 1000);
  }

  // Start when page loads
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }

})();
