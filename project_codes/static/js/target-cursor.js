/**
 * Target Cursor Animation
 * Vanilla JavaScript implementation of React Bits Target Cursor
 */

(function() {
  'use strict';

  // Configuration
  const config = {
    targetSelector: '.cursor-target',
    spinDuration: 2,
    hoverDuration: 0.2,
    parallaxOn: true,
    borderWidth: 3,
    cornerSize: 14
  };

  // Check if mobile
  const isMobile = () => {
    const hasTouchScreen = 'ontouchstart' in window || navigator.maxTouchPoints > 0;
    const isSmallScreen = window.innerWidth <= 768;
    const userAgent = navigator.userAgent || navigator.vendor || window.opera;
    const mobileRegex = /android|webos|iphone|ipad|ipod|blackberry|iemobile|opera mini/i;
    const isMobileUserAgent = mobileRegex.test(userAgent.toLowerCase());
    return (hasTouchScreen && isSmallScreen) || isMobileUserAgent;
  };

  if (isMobile() || !window.gsap) {
    console.log('Target cursor disabled: mobile device or GSAP not available');
    return;
  }

  // State
  let cursorElement = null;
  let dotElement = null;
  let corners = [];
  let spinTimeline = null;
  let activeTarget = null;
  let currentLeaveHandler = null;
  let targetCornerPositions = null;
  let activeStrength = 0;
  let resumeTimeout = null;
  let tickerFunction = null;

  // Create cursor elements
  function createCursor() {
    const wrapper = document.createElement('div');
    wrapper.className = 'target-cursor-wrapper';
    wrapper.innerHTML = `
      <div class="target-cursor-dot"></div>
      <div class="target-cursor-corner corner-tl"></div>
      <div class="target-cursor-corner corner-tr"></div>
      <div class="target-cursor-corner corner-br"></div>
      <div class="target-cursor-corner corner-bl"></div>
    `;
    
    document.body.appendChild(wrapper);
    document.body.classList.add('custom-cursor');
    
    cursorElement = wrapper;
    dotElement = wrapper.querySelector('.target-cursor-dot');
    corners = Array.from(wrapper.querySelectorAll('.target-cursor-corner'));
    
    return wrapper;
  }

  // Move cursor
  function moveCursor(x, y) {
    if (!cursorElement) return;
    gsap.to(cursorElement, {
      x: x,
      y: y,
      duration: 0.1,
      ease: 'power3.out'
    });
  }

  // Create spin timeline
  function createSpinTimeline() {
    if (spinTimeline) {
      spinTimeline.kill();
    }
    spinTimeline = gsap.timeline({ repeat: -1 })
      .to(cursorElement, { 
        rotation: '+=360', 
        duration: config.spinDuration, 
        ease: 'none' 
      });
  }

  // Ticker function for parallax effect
  function createTickerFunction() {
    return function() {
      if (!targetCornerPositions || !cursorElement || !corners.length) {
        return;
      }

      const strength = activeStrength;
      if (strength === 0) return;

      const cursorX = gsap.getProperty(cursorElement, 'x');
      const cursorY = gsap.getProperty(cursorElement, 'y');

      corners.forEach((corner, i) => {
        const currentX = gsap.getProperty(corner, 'x');
        const currentY = gsap.getProperty(corner, 'y');

        const targetX = targetCornerPositions[i].x - cursorX;
        const targetY = targetCornerPositions[i].y - cursorY;

        const finalX = currentX + (targetX - currentX) * strength;
        const finalY = currentY + (targetY - currentY) * strength;

        const duration = strength >= 0.99 ? (config.parallaxOn ? 0.2 : 0) : 0.05;

        gsap.to(corner, {
          x: finalX,
          y: finalY,
          duration: duration,
          ease: duration === 0 ? 'none' : 'power1.out',
          overwrite: 'auto'
        });
      });
    };
  }

  // Cleanup target
  function cleanupTarget(target) {
    if (currentLeaveHandler && target) {
      target.removeEventListener('mouseleave', currentLeaveHandler);
    }
    currentLeaveHandler = null;
  }

  // Handle mouse enter on target
  function handleTargetEnter(e) {
    const directTarget = e.target;
    const allTargets = [];
    let current = directTarget;
    
    while (current && current !== document.body) {
      if (current.matches(config.targetSelector)) {
        allTargets.push(current);
      }
      current = current.parentElement;
    }
    
    const target = allTargets[0] || null;
    if (!target || !cursorElement || !corners.length) return;
    if (activeTarget === target) return;
    
    if (activeTarget) {
      cleanupTarget(activeTarget);
    }
    
    if (resumeTimeout) {
      clearTimeout(resumeTimeout);
      resumeTimeout = null;
    }

    activeTarget = target;
    corners.forEach(corner => gsap.killTweensOf(corner));

    gsap.killTweensOf(cursorElement, 'rotation');
    spinTimeline?.pause();
    gsap.set(cursorElement, { rotation: 0 });

    const rect = target.getBoundingClientRect();
    const cursorX = gsap.getProperty(cursorElement, 'x');
    const cursorY = gsap.getProperty(cursorElement, 'y');

    targetCornerPositions = [
      { x: rect.left - config.borderWidth, y: rect.top - config.borderWidth },
      { x: rect.right + config.borderWidth - config.cornerSize, y: rect.top - config.borderWidth },
      { x: rect.right + config.borderWidth - config.cornerSize, y: rect.bottom + config.borderWidth - config.cornerSize },
      { x: rect.left - config.borderWidth, y: rect.bottom + config.borderWidth - config.cornerSize }
    ];

    gsap.ticker.add(tickerFunction);

    gsap.to({ value: activeStrength }, {
      value: 1,
      duration: config.hoverDuration,
      ease: 'power2.out',
      onUpdate: function() {
        activeStrength = this.targets()[0].value;
      }
    });

    corners.forEach((corner, i) => {
      gsap.to(corner, {
        x: targetCornerPositions[i].x - cursorX,
        y: targetCornerPositions[i].y - cursorY,
        duration: 0.2,
        ease: 'power2.out'
      });
    });

    const leaveHandler = function() {
      gsap.ticker.remove(tickerFunction);

      targetCornerPositions = null;
      activeStrength = 0;
      activeTarget = null;

      if (corners.length) {
        gsap.killTweensOf(corners);
        const positions = [
          { x: -config.cornerSize * 1.5, y: -config.cornerSize * 1.5 },
          { x: config.cornerSize * 0.5, y: -config.cornerSize * 1.5 },
          { x: config.cornerSize * 0.5, y: config.cornerSize * 0.5 },
          { x: -config.cornerSize * 1.5, y: config.cornerSize * 0.5 }
        ];
        
        const tl = gsap.timeline();
        corners.forEach((corner, index) => {
          tl.to(corner, {
            x: positions[index].x,
            y: positions[index].y,
            duration: 0.3,
            ease: 'power3.out'
          }, 0);
        });
      }

      resumeTimeout = setTimeout(() => {
        if (!activeTarget && cursorElement && spinTimeline) {
          const currentRotation = gsap.getProperty(cursorElement, 'rotation');
          const normalizedRotation = currentRotation % 360;
          
          spinTimeline.kill();
          spinTimeline = gsap.timeline({ repeat: -1 })
            .to(cursorElement, { 
              rotation: '+=360', 
              duration: config.spinDuration, 
              ease: 'none' 
            });
          
          gsap.to(cursorElement, {
            rotation: normalizedRotation + 360,
            duration: config.spinDuration * (1 - normalizedRotation / 360),
            ease: 'none',
            onComplete: () => {
              spinTimeline?.restart();
            }
          });
        }
        resumeTimeout = null;
      }, 50);

      cleanupTarget(target);
    };

    currentLeaveHandler = leaveHandler;
    target.addEventListener('mouseleave', leaveHandler);
  }

  // Handle scroll
  function handleScroll() {
    if (!activeTarget || !cursorElement) return;
    
    const mouseX = gsap.getProperty(cursorElement, 'x');
    const mouseY = gsap.getProperty(cursorElement, 'y');
    const elementUnderMouse = document.elementFromPoint(mouseX, mouseY);
    
    const isStillOverTarget = elementUnderMouse && 
      (elementUnderMouse === activeTarget || 
       elementUnderMouse.closest(config.targetSelector) === activeTarget);
    
    if (!isStillOverTarget && currentLeaveHandler) {
      currentLeaveHandler();
    }
  }

  // Handle mouse down
  function handleMouseDown() {
    if (!dotElement) return;
    gsap.to(dotElement, { scale: 0.7, duration: 0.3 });
    gsap.to(cursorElement, { scale: 0.9, duration: 0.2 });
  }

  // Handle mouse up
  function handleMouseUp() {
    if (!dotElement) return;
    gsap.to(dotElement, { scale: 1, duration: 0.3 });
    gsap.to(cursorElement, { scale: 1, duration: 0.2 });
  }

  // Initialize
  function init() {
    if (!document.body) {
      document.addEventListener('DOMContentLoaded', init);
      return;
    }

    createCursor();
    tickerFunction = createTickerFunction();

    // Set initial position
    gsap.set(cursorElement, {
      xPercent: -50,
      yPercent: -50,
      x: window.innerWidth / 2,
      y: window.innerHeight / 2
    });

    createSpinTimeline();

    // Event listeners
    window.addEventListener('mousemove', (e) => moveCursor(e.clientX, e.clientY));
    window.addEventListener('mouseover', handleTargetEnter, { passive: true });
    window.addEventListener('scroll', handleScroll, { passive: true });
    window.addEventListener('mousedown', handleMouseDown);
    window.addEventListener('mouseup', handleMouseUp);

    console.log('Target cursor initialized');
  }

  // Start initialization
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }

})();
