// --- Ultra Effects Module ---

document.addEventListener("DOMContentLoaded", () => {
    // 1. Setup Custom Cursor
    const cursor = document.createElement('div');
    cursor.classList.add('ultra-cursor');
    document.body.appendChild(cursor);

    const aura = document.createElement('div');
    aura.classList.add('ultra-cursor-aura');
    document.body.appendChild(aura);

    let mouseX = window.innerWidth / 2;
    let mouseY = window.innerHeight / 2;
    let auraX = mouseX;
    let auraY = mouseY;

    window.addEventListener('mousemove', (e) => {
        mouseX = e.clientX;
        mouseY = e.clientY;
        cursor.style.left = mouseX + 'px';
        cursor.style.top = mouseY + 'px';
    });

    // Smooth aura trailing
    function animateAura() {
        auraX += (mouseX - auraX) * 0.15;
        auraY += (mouseY - auraY) * 0.15;
        aura.style.left = auraX + 'px';
        aura.style.top = auraY + 'px';
        requestAnimationFrame(animateAura);
    }
    animateAura();

    // Hover states for interactive elements
    const interactives = document.querySelectorAll('a, button, input, .card, .prep-step, .technique-box, .option, .interactive-area');
    interactives.forEach(el => {
        el.addEventListener('mouseenter', () => {
            cursor.classList.add('hover');
            aura.classList.add('hover');
        });
        el.addEventListener('mouseleave', () => {
            cursor.classList.remove('hover');
            aura.classList.remove('hover');
        });
    });

    // 2. Setup Particle Canvas Background
    const canvas = document.createElement('canvas');
    canvas.id = 'ultra-canvas';
    document.body.insertBefore(canvas, document.body.firstChild);
    const ctx = canvas.getContext('2d');

    let particlesArray;

    function resize() {
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
    }
    window.addEventListener('resize', resize);
    resize();

    class Particle {
        constructor(x, y, dx, dy, size) {
            this.x = x;
            this.y = y;
            this.dx = dx;
            this.dy = dy;
            this.size = size;
        }
        draw() {
            ctx.beginPath();
            ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2, false);
            // Default color, fallback if CSS var not present
            ctx.fillStyle = 'rgba(56, 189, 248, 0.5)';
            ctx.fill();
        }
        update() {
            if (this.x > canvas.width || this.x < 0) this.dx = -this.dx;
            if (this.y > canvas.height || this.y < 0) this.dy = -this.dy;

            // Mouse Interaction (Push effect)
            let dxMouse = mouseX - this.x;
            let dyMouse = mouseY - this.y;
            let distance = Math.sqrt(dxMouse * dxMouse + dyMouse * dyMouse);
            if (distance < 120) {
                this.x -= dxMouse * 0.05;
                this.y -= dyMouse * 0.05;
            }

            this.x += this.dx;
            this.y += this.dy;
            this.draw();
        }
    }

    function initParticles() {
        particlesArray = [];
        let numParticles = (canvas.width * canvas.height) / 10000;
        for (let i = 0; i < numParticles; i++) {
            let size = Math.random() * 2 + 1;
            let x = Math.random() * (innerWidth - size * 2) + size;
            let y = Math.random() * (innerHeight - size * 2) + size;
            let dx = (Math.random() - 0.5) * 1;
            let dy = (Math.random() - 0.5) * 1;
            particlesArray.push(new Particle(x, y, dx, dy, size));
        }
    }

    function animateParticles() {
        requestAnimationFrame(animateParticles);
        ctx.clearRect(0, 0, innerWidth, innerHeight);
        
        for (let i = 0; i < particlesArray.length; i++) {
            particlesArray[i].update();
        }
        
        // Connect close particles with laser lines
        for (let a = 0; a < particlesArray.length; a++) {
            for (let b = a; b < particlesArray.length; b++) {
                let dx = particlesArray[a].x - particlesArray[b].x;
                let dy = particlesArray[a].y - particlesArray[b].y;
                let distance = dx * dx + dy * dy;
                
                if (distance < 9000) {
                    ctx.strokeStyle = `rgba(192, 132, 252, ${1 - distance/9000})`; // Purple laser connections
                    ctx.lineWidth = 1;
                    ctx.beginPath();
                    ctx.moveTo(particlesArray[a].x, particlesArray[a].y);
                    ctx.lineTo(particlesArray[b].x, particlesArray[b].y);
                    ctx.stroke();
                }
            }
        }
    }
    
    initParticles();
    animateParticles();

    // 3. 3D Card Tilt Effect (Disabled as per user request to prevent distraction)
    const cards = document.querySelectorAll('.card');
    cards.forEach(card => {
        // card.classList.add('tilt-card');
    });

    // 4. Add Ultra classes to headers and buttons
    const mainHeaders = document.querySelectorAll('h1');
    mainHeaders.forEach(h => h.classList.add('ultra-title'));

    const buttons = document.querySelectorAll('.btn, .play-btn');
    buttons.forEach(b => b.classList.add('btn-ultra'));

});
