/* ═══════════════════════════════════════════
   ECONOVUS — Hero Particle System
   Lightweight canvas-based floating leaves
   ═══════════════════════════════════════════ */

export function initParticles(canvasId) {
  const canvas = document.getElementById(canvasId);
  if (!canvas) return;

  const ctx = canvas.getContext('2d');
  let width, height;
  let particles = [];
  let animationId;

  function resize() {
    width = canvas.width = canvas.offsetWidth;
    height = canvas.height = canvas.offsetHeight;
  }

  class Particle {
    constructor() {
      this.reset();
    }

    reset() {
      this.x = Math.random() * width;
      this.y = Math.random() * height;
      this.size = Math.random() * 3 + 1;
      this.speedX = (Math.random() - 0.5) * 0.3;
      this.speedY = Math.random() * -0.4 - 0.1;
      this.opacity = Math.random() * 0.3 + 0.05;
      this.rotation = Math.random() * Math.PI * 2;
      this.rotationSpeed = (Math.random() - 0.5) * 0.02;
      
      // Green palette
      const colors = [
        { r: 164, g: 187, b: 18 },   // lime
        { r: 86,  g: 137, b: 27 },   // mid green
        { r: 39,  g: 101, b: 26 },   // forest
        { r: 14,  g: 83,  b: 20 },   // deep
      ];
      this.color = colors[Math.floor(Math.random() * colors.length)];
    }

    update() {
      this.x += this.speedX;
      this.y += this.speedY;
      this.rotation += this.rotationSpeed;

      // Subtle wave motion
      this.x += Math.sin(this.y * 0.01) * 0.2;

      // Reset when off-screen
      if (this.y < -10 || this.x < -10 || this.x > width + 10) {
        this.x = Math.random() * width;
        this.y = height + 10;
      }
    }

    draw() {
      ctx.save();
      ctx.translate(this.x, this.y);
      ctx.rotate(this.rotation);
      ctx.globalAlpha = this.opacity;

      // Draw a simple leaf shape
      ctx.beginPath();
      ctx.ellipse(0, 0, this.size * 0.6, this.size * 1.5, 0, 0, Math.PI * 2);
      ctx.fillStyle = `rgba(${this.color.r}, ${this.color.g}, ${this.color.b}, ${this.opacity})`;
      ctx.fill();

      ctx.restore();
    }
  }

  function init() {
    resize();
    particles = [];
    const count = Math.min(Math.floor(width * height / 15000), 60);
    
    for (let i = 0; i < count; i++) {
      particles.push(new Particle());
    }
  }

  function animate() {
    ctx.clearRect(0, 0, width, height);
    
    particles.forEach(p => {
      p.update();
      p.draw();
    });

    animationId = requestAnimationFrame(animate);
  }

  // Handle resize
  let resizeTimeout;
  window.addEventListener('resize', () => {
    clearTimeout(resizeTimeout);
    resizeTimeout = setTimeout(() => {
      resize();
    }, 200);
  });

  // Reduce animation when not visible
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        if (!animationId) animate();
      } else {
        cancelAnimationFrame(animationId);
        animationId = null;
      }
    });
  }, { threshold: 0.1 });

  observer.observe(canvas);

  init();
  animate();
}
