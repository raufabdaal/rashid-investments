/* ============================================
   RASHID INVESTMENTS — app.js
   All interactivity: canvas particles, scroll 
   reveal, nav tracking, property filters, 
   auto tabs, TradingView, WhatsApp links, 
   and contact form.
   ============================================ */

/* ---------- SAFE CONFIG ACCESS ----------
   Because config.js is gitignored, we need to
   handle the case where it doesn't load (e.g.
   on Vercel without the file). Fallback to
   placeholder values so the site doesn't crash.
   ---------------------------------------- */
const WHATSAPP_NUMBER = (typeof CONFIG !== 'undefined' && CONFIG.WHATSAPP_NUMBER)
  ? CONFIG.WHATSAPP_NUMBER
  : '256700000000';

/* Build WhatsApp URL with pre-filled message */
const WHATSAPP_URL = `https://wa.me/${+256757156267}?text=${encodeURIComponent('Hello Rashid, I visited your website and I\'m interested in learning more about Rashid Investments.')}`;

/* ============================================
   1. WHATSAPP LINK SETUP
   Sets the href on every WhatsApp button/link
   so they all open the same chat. We do this
   in JS because the number lives in config.js.
   ============================================ */
function initWhatsAppLinks() {
  const ids = ['navWhatsapp', 'mobileWhatsapp', 'heroWhatsapp', 'contactWhatsapp', 'contactWhatsappBtn'];
  ids.forEach(id => {
    const el = document.getElementById(id);
    if (el) el.href = WHATSAPP_URL;
  });
  console.log('[RI] WhatsApp links initialized');
}

/* ============================================
   2. MOBILE NAVIGATION
   Hamburger toggles full-screen overlay.
   Links close the menu on click.
   ============================================ */
function initMobileNav() {
  const hamburger = document.getElementById('navHamburger');
  const menu = document.getElementById('mobileMenu');
  if (!hamburger || !menu) return;

  hamburger.addEventListener('click', () => {
    hamburger.classList.toggle('active');
    menu.classList.toggle('active');
    // Prevent body scroll when menu is open
    document.body.style.overflow = menu.classList.contains('active') ? 'hidden' : '';
  });

  // Close menu when a link is clicked
  menu.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', () => {
      hamburger.classList.remove('active');
      menu.classList.remove('active');
      document.body.style.overflow = '';
    });
  });

  console.log('[RI] Mobile nav initialized');
}

/* ============================================
   3. SCROLL-BASED NAV LINK HIGHLIGHTING
   Uses IntersectionObserver to track which
   section is in view and highlights the
   corresponding nav link. More performant
   than scroll event listeners.
   ============================================ */
function initScrollTracking() {
  const sections = document.querySelectorAll('section[id]');
  const navLinks = document.querySelectorAll('.nav-link[data-section]');

  /* When a section enters the viewport center,
     mark its nav link as active */
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const sectionId = entry.target.id;
        navLinks.forEach(link => {
          if (link.dataset.section === sectionId) {
            link.classList.add('active');
          } else {
            link.classList.remove('active');
          }
        });
      }
    });
  }, {
    /* rootMargin shifts the detection zone so it triggers
       when a section reaches roughly the top third of the viewport */
    rootMargin: '-30% 0px -60% 0px',
    threshold: 0
  });

  sections.forEach(section => observer.observe(section));
  console.log('[RI] Scroll tracking initialized');
}

/* ============================================
   4. SCROLL REVEAL ANIMATION
   Elements with .scroll-reveal class start
   invisible and fade/slide in when scrolled
   into view. One-time trigger (no re-hide).
   ============================================ */
function initScrollReveal() {
  const reveals = document.querySelectorAll('.scroll-reveal');

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('revealed');
        /* Once revealed, stop watching this element
           to save performance */
        observer.unobserve(entry.target);
      }
    });
  }, {
    threshold: 0.1,
    rootMargin: '0px 0px -40px 0px'
  });

  reveals.forEach(el => observer.observe(el));
  console.log(`[RI] Scroll reveal: watching ${reveals.length} elements`);
}

/* ============================================
   5. HERO CONSTELLATION CANVAS
   Creates a living particle field with:
   - 80 small gold dots moving slowly
   - Lines between dots within 150px
   - Mouse repulsion effect
   This is the hero's personality.
   ============================================ */
function initHeroCanvas() {
  const canvas = document.getElementById('heroCanvas');
  if (!canvas) return;

  const ctx = canvas.getContext('2d');
  let width, height;
  let mouseX = -9999;
  let mouseY = -9999;
  const PARTICLE_COUNT = 80;
  const CONNECTION_DISTANCE = 150;
  const MOUSE_REPEL_DISTANCE = 200;
  const particles = [];

  /* Resize canvas to match hero dimensions.
     Called on init and window resize. */
  function resize() {
    const hero = document.getElementById('hero');
    width = canvas.width = hero.offsetWidth;
    height = canvas.height = hero.offsetHeight;
  }

  /* Create a single particle with random position and velocity */
  function createParticle() {
    return {
      x: Math.random() * width,
      y: Math.random() * height,
      /* Very slow movement — max ±0.3px per frame */
      vx: (Math.random() - 0.5) * 0.6,
      vy: (Math.random() - 0.5) * 0.6,
      radius: 1.5
    };
  }

  /* Initialize all particles */
  function init() {
    resize();
    particles.length = 0;
    for (let i = 0; i < PARTICLE_COUNT; i++) {
      particles.push(createParticle());
    }
  }

  /* Main animation loop — runs every frame */
  function animate() {
    ctx.clearRect(0, 0, width, height);

    for (let i = 0; i < particles.length; i++) {
      const p = particles[i];

      /* Mouse repulsion: if cursor is near, push particle away.
         Uses a smooth inverse-square falloff so particles
         drift gently rather than snap. */
      const dx = p.x - mouseX;
      const dy = p.y - mouseY;
      const dist = Math.sqrt(dx * dx + dy * dy);
      if (dist < MOUSE_REPEL_DISTANCE && dist > 0) {
        const force = (MOUSE_REPEL_DISTANCE - dist) / MOUSE_REPEL_DISTANCE;
        p.vx += (dx / dist) * force * 0.3;
        p.vy += (dy / dist) * force * 0.3;
      }

      /* Apply velocity with dampening to prevent runaway speed */
      p.vx *= 0.99;
      p.vy *= 0.99;
      p.x += p.vx;
      p.y += p.vy;

      /* Wrap around edges so particles never disappear */
      if (p.x < 0) p.x = width;
      if (p.x > width) p.x = 0;
      if (p.y < 0) p.y = height;
      if (p.y > height) p.y = 0;

      /* Draw particle dot */
      ctx.beginPath();
      ctx.arc(p.x, p.y, p.radius, 0, Math.PI * 2);
      ctx.fillStyle = 'rgba(198, 153, 63, 0.3)';
      ctx.fill();

      /* Draw connection lines to nearby particles.
         Line opacity is inversely proportional to distance —
         closer particles have more visible connections. */
      for (let j = i + 1; j < particles.length; j++) {
        const p2 = particles[j];
        const cdx = p.x - p2.x;
        const cdy = p.y - p2.y;
        const cdist = Math.sqrt(cdx * cdx + cdy * cdy);

        if (cdist < CONNECTION_DISTANCE) {
          const opacity = (1 - cdist / CONNECTION_DISTANCE) * 0.15;
          ctx.beginPath();
          ctx.moveTo(p.x, p.y);
          ctx.lineTo(p2.x, p2.y);
          ctx.strokeStyle = `rgba(198, 153, 63, ${opacity})`;
          ctx.lineWidth = 0.5;
          ctx.stroke();
        }
      }
    }

    requestAnimationFrame(animate);
  }

  /* Track mouse position relative to canvas */
  canvas.addEventListener('mousemove', (e) => {
    const rect = canvas.getBoundingClientRect();
    mouseX = e.clientX - rect.left;
    mouseY = e.clientY - rect.top;
  });

  /* Reset mouse when it leaves the canvas area */
  canvas.addEventListener('mouseleave', () => {
    mouseX = -9999;
    mouseY = -9999;
  });

  /* Handle window resize — recalculate canvas dimensions */
  window.addEventListener('resize', () => {
    resize();
  });

  init();
  animate();
  console.log('[RI] Hero canvas initialized with', PARTICLE_COUNT, 'particles');
}

/* ============================================
   6. PROPERTY FILTER SYSTEM
   Filter buttons show/hide property cards
   based on data-type attribute. Uses CSS
   class toggle rather than DOM manipulation
   for better performance.
   ============================================ */
function initPropertyFilters() {
  const buttons = document.querySelectorAll('.filter-btn');
  const cards = document.querySelectorAll('.property-card');

  buttons.forEach(btn => {
    btn.addEventListener('click', () => {
      /* Update active button state */
      buttons.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');

      const filter = btn.dataset.filter;
      console.log('[RI] Property filter:', filter);

      /* Show/hide cards with a brief animation */
      cards.forEach(card => {
        if (filter === 'all' || card.dataset.type === filter) {
          card.classList.remove('hidden');
          /* Re-trigger reveal animation for freshly shown cards */
          card.style.opacity = '0';
          card.style.transform = 'translateY(16px)';
          requestAnimationFrame(() => {
            card.style.transition = 'opacity 0.4s ease, transform 0.4s ease';
            card.style.opacity = '1';
            card.style.transform = 'translateY(0)';
          });
        } else {
          card.classList.add('hidden');
        }
      });
    });
  });

  console.log('[RI] Property filters initialized');
}

/* ============================================
   7. AUTOMOTIVE TABS
   Switches between Sales, Rental, and Mods
   panels. Only one visible at a time.
   ============================================ */
function initAutoTabs() {
  const tabs = document.querySelectorAll('.auto-tab');
  const panels = document.querySelectorAll('.auto-panel');

  tabs.forEach(tab => {
    tab.addEventListener('click', () => {
      /* Update active tab */
      tabs.forEach(t => t.classList.remove('active'));
      tab.classList.add('active');

      /* Show matching panel, hide others */
      const target = tab.dataset.auto;
      panels.forEach(panel => {
        if (panel.id === `panel-${target}`) {
          panel.classList.add('active');
          /* Trigger scroll reveal on newly visible cards */
          panel.querySelectorAll('.scroll-reveal:not(.revealed)').forEach(el => {
            el.classList.add('revealed');
          });
        } else {
          panel.classList.remove('active');
        }
      });

      console.log('[RI] Auto tab:', target);
    });
  });

  console.log('[RI] Automotive tabs initialized');
}

/* ============================================
   8. TRADINGVIEW WIDGET
   Loads the TradingView library dynamically
   and initializes the chart widget. We load
   it via script tag injection rather than 
   inline to keep the HTML clean and control
   the timing.
   ============================================ */
function initTradingView() {
  const container = document.getElementById('tradingview_widget');
  if (!container) return;

  /* Dynamically load the TradingView library */
  const script = document.createElement('script');
  script.src = 'https://s3.tradingview.com/tv.js';
  script.async = true;

  script.onload = () => {
    try {
      /* Initialize the widget with dark theme settings
         matching our design system */
      new TradingView.widget({
        autosize: true,
        symbol: 'OANDA:XAUUSD',
        interval: '60',
        timezone: 'Africa/Nairobi',
        theme: 'dark',
        style: '1',
        locale: 'en',
        toolbar_bg: '#0D0D0D',
        enable_publishing: false,
        withdateranges: true,
        hide_side_toolbar: false,
        allow_symbol_change: true,
        watchlist: [
          'OANDA:XAUUSD',
          'FX:EURUSD',
          'FX:GBPUSD',
          'FX:USDJPY',
          'FX:USDKES'
        ],
        container_id: 'tradingview_widget'
      });
      console.log('[RI] TradingView widget initialized');
    } catch (err) {
      console.error('[RI] TradingView init failed:', err);
      /* Show a fallback message instead of a broken widget */
      container.innerHTML = `
        <div style="display:flex;align-items:center;justify-content:center;height:100%;
                    color:rgba(240,237,232,0.3);font-family:'DM Mono',monospace;font-size:0.8rem;
                    text-align:center;padding:2rem;">
          Live chart unavailable — visit 
          <a href="https://tradingview.com" target="_blank" style="color:#C6993F;margin-left:4px;">TradingView</a>
        </div>`;
    }
  };

  script.onerror = () => {
    console.error('[RI] Failed to load TradingView script');
    container.innerHTML = `
      <div style="display:flex;align-items:center;justify-content:center;height:100%;
                  color:rgba(240,237,232,0.3);font-family:'DM Mono',monospace;font-size:0.8rem;
                  text-align:center;padding:2rem;">
        Live chart unavailable — visit 
        <a href="https://tradingview.com" target="_blank" style="color:#C6993F;margin-left:4px;">TradingView</a>
      </div>`;
  };

  document.body.appendChild(script);
}

/* ============================================
   9. CONTACT FORM HANDLER
   Since there's no backend, this opens a 
   mailto: link with the form data pre-filled.
   This way the message goes directly to 
   Rashid's email without needing a server.
   ============================================ */
function initContactForm() {
  const form = document.getElementById('contactForm');
  if (!form) return;

  form.addEventListener('submit', (e) => {
    e.preventDefault();

    const name = document.getElementById('formName').value.trim();
    const email = document.getElementById('formEmail').value.trim();
    const interest = document.getElementById('formInterest').value;
    const message = document.getElementById('formMessage').value.trim();

    /* Basic validation — HTML5 required handles most of it,
       but we double-check here */
    if (!name || !email || !interest || !message) {
      alert('Please fill in all fields.');
      return;
    }

    console.log('[RI] Form submitted:', { name, email, interest, message });

    /* Build mailto URL with structured body */
    const subject = encodeURIComponent(`[Rashid Investments] ${interest} Inquiry from ${name}`);
    const body = encodeURIComponent(
      `Name: ${name}\n` +
      `Email: ${email}\n` +
      `Interest: ${interest}\n\n` +
      `Message:\n${message}\n\n` +
      `---\nSent from rashidinvestments.com`
    );

    const mailtoURL = `mailto:sserunjogirashiddonz@gmail.com?subject=${subject}&body=${body}`;
    window.location.href = mailtoURL;

    /* Show confirmation to user */
    const submitBtn = form.querySelector('.btn-submit');
    const originalText = submitBtn.textContent;
    submitBtn.textContent = '✓ Opening Email Client...';
    submitBtn.style.background = 'var(--gold)';
    submitBtn.style.color = '#080808';
    submitBtn.style.borderColor = 'var(--gold)';

    setTimeout(() => {
      submitBtn.textContent = originalText;
      submitBtn.style.background = '';
      submitBtn.style.color = '';
      submitBtn.style.borderColor = '';
    }, 3000);
  });

  console.log('[RI] Contact form initialized');
}

/* ============================================
   10. SMOOTH SCROLL FOR ANCHOR LINKS
   Override default anchor behavior to use
   smooth scrolling with offset for the
   fixed navbar height.
   ============================================ */
function initSmoothScroll() {
  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', (e) => {
      const targetId = anchor.getAttribute('href');
      if (targetId === '#') return; // Skip WhatsApp links etc.

      const target = document.querySelector(targetId);
      if (!target) return;

      e.preventDefault();

      /* 72px offset accounts for the sticky navbar height
         plus a small breathing room */
      const navHeight = 72;
      const targetPosition = target.getBoundingClientRect().top + window.pageYOffset - navHeight;

      window.scrollTo({
        top: targetPosition,
        behavior: 'smooth'
      });
    });
  });

  console.log('[RI] Smooth scroll initialized');
}

/* ============================================
   11. NAV SCROLL EFFECT
   Slightly darken nav background when user
   scrolls past the hero to increase contrast
   against page content.
   ============================================ */
function initNavScroll() {
  const nav = document.getElementById('nav');
  if (!nav) return;

  window.addEventListener('scroll', () => {
    if (window.scrollY > 100) {
      nav.style.background = 'rgba(8,8,8,0.95)';
    } else {
      nav.style.background = 'rgba(8,8,8,0.85)';
    }
  }, { passive: true });
}

/* ============================================
   INITIALIZE ALL MODULES
   Wait for DOM to be fully parsed before
   running any code. Each init function is
   isolated so a failure in one doesn't
   crash the others.
   ============================================ */
document.addEventListener('DOMContentLoaded', () => {
  console.log('[RI] Rashid Investments — Initializing...');

  try { initWhatsAppLinks(); } catch (e) { console.error('[RI] WhatsApp init error:', e); }
  try { initMobileNav(); } catch (e) { console.error('[RI] Mobile nav error:', e); }
  try { initScrollTracking(); } catch (e) { console.error('[RI] Scroll tracking error:', e); }
  try { initScrollReveal(); } catch (e) { console.error('[RI] Scroll reveal error:', e); }
  try { initHeroCanvas(); } catch (e) { console.error('[RI] Canvas error:', e); }
  try { initPropertyFilters(); } catch (e) { console.error('[RI] Property filters error:', e); }
  try { initAutoTabs(); } catch (e) { console.error('[RI] Auto tabs error:', e); }
  try { initTradingView(); } catch (e) { console.error('[RI] TradingView error:', e); }
  try { initContactForm(); } catch (e) { console.error('[RI] Contact form error:', e); }
  try { initSmoothScroll(); } catch (e) { console.error('[RI] Smooth scroll error:', e); }
  try { initNavScroll(); } catch (e) { console.error('[RI] Nav scroll error:', e); }

  console.log('[RI] All systems initialized ✓');
});
