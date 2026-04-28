// ========================================
// LAB-NUMERIQUE-IA - INTERACTIVITÉ
// ========================================

// Données des outils
const toolsData = {
    "tools": [
        {
            "id": "vscode",
            "nom": "VS Code",
            "famille": "editeur",
            "niveau": "debutant",
            "role": "Éditeur de code complet avec extensions, terminal intégré et Git",
            "icon": "fa-code"
        },
        {
            "id": "git",
            "nom": "Git",
            "famille": "versioning",
            "niveau": "debutant",
            "role": "Versioning décentralisé, historique des modifications, branches",
            "icon": "fa-code-branch"
        },
        {
            "id": "github",
            "nom": "GitHub",
            "famille": "collaboration",
            "niveau": "debutant",
            "role": "Plateforme de collaboration, dépôts, issues, PR",
            "icon": "fa-github"
        },
        {
            "id": "python",
            "nom": "Python",
            "famille": "langage",
            "niveau": "intermediaire",
            "role": "Automatisation, scripts, génération de documents",
            "icon": "fa-python"
        },
        {
            "id": "htmlcss",
            "nom": "HTML/CSS/JS",
            "famille": "frontend",
            "niveau": "debutant",
            "role": "Structure, style et interactivité des pages web",
            "icon": "fa-html5"
        },
        {
            "id": "chatgpt",
            "nom": "IA Assistants",
            "famille": "ia",
            "niveau": "debutant",
            "role": "Génération, correction, documentation et pédagogie",
            "icon": "fa-robot"
        },
        {
            "id": "github-actions",
            "nom": "GitHub Actions",
            "famille": "collaboration",
            "niveau": "avance",
            "role": "CI/CD, tests automatisés, déploiement",
            "icon": "fa-cogs"
        },
        {
            "id": "php",
            "nom": "PHP",
            "famille": "langage",
            "niveau": "intermediaire",
            "role": "Backend léger, API, lecture JSON",
            "icon": "fa-server"
        }
    ]
};

// Fonction pour afficher les outils avec filtrage
function renderTools(filter = 'all') {
    const container = document.getElementById('tools-container');
    if (!container) return;

    const filteredTools = filter === 'all'
        ? toolsData.tools
        : toolsData.tools.filter(tool => tool.famille === filter);

    container.innerHTML = filteredTools.map(tool => `
        <div class="col-md-6 col-lg-3">
            <div class="tool-card">
                <div class="tool-icon">
                    <i class="fab ${tool.icon}"></i>
                </div>
                <span class="tool-badge">${getNiveauLabel(tool.niveau)}</span>
                <h4>${tool.nom}</h4>
                <p>${tool.role}</p>
                <small style="color: var(--ctm-secondary);">${getFamilleLabel(tool.famille)}</small>
            </div>
        </div>
    `).join('');
}

function getNiveauLabel(niveau) {
    const labels = {
        'debutant': '🟢 Débutant',
        'intermediaire': '🟡 Intermédiaire',
        'avance': '🔴 Avancé'
    };
    return labels[niveau] || niveau;
}

function getFamilleLabel(famille) {
    const labels = {
        'editeur': 'Éditeur',
        'versioning': 'Versioning',
        'collaboration': 'Collaboration',
        'langage': 'Langage',
        'frontend': 'Frontend',
        'ia': 'IA'
    };
    return labels[famille] || famille;
}

// Animation smooth scroll
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Navbar scroll effect
window.addEventListener('scroll', () => {
    const navbar = document.querySelector('.navbar');
    if (window.scrollY > 50) {
        navbar.style.padding = '0.5rem 0';
        navbar.style.background = 'rgba(26, 55, 77, 0.98)';
    } else {
        navbar.style.padding = '1rem 0';
    }
});

// Tool filters
document.querySelectorAll('.btn-filter').forEach(btn => {
    btn.addEventListener('click', () => {
        document.querySelectorAll('.btn-filter').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        const filter = btn.getAttribute('data-filter');
        renderTools(filter);
    });
});

// Infographie interactive
document.querySelectorAll('.node').forEach(node => {
    node.addEventListener('click', () => {
        const phase = node.getAttribute('data-phase');
        showPhaseInfo(phase);
    });
});

function showPhaseInfo(phase) {
    const messages = {
        'comprendre': '🔍 Comprendre : Identifier le rôle exact de l'outil ou du concept. Analyser avant d'agir.',
        'pratiquer': '⚙️ Pratiquer : Réaliser un exercice court et vérifiable. L'action concrète.',
        'documenter': '📝 Documenter : Produire une trace utile et réutilisable. La mémoire du projet.',
        'transmettre': '📢 Transmettre : Expliquer à une autre personne. La maîtrise confirmée.',
        'iterer': '🔄 Itérer : Recommencer le cycle avec plus de profondeur. L'amélioration continue.'
    };

    // Créer ou mettre à jour une notification
    let notification = document.querySelector('.phase-notification');
    if (!notification) {
        notification = document.createElement('div');
        notification.className = 'phase-notification';
        document.body.appendChild(notification);
    }

    notification.innerHTML = messages[phase] || 'Cycle CTM en action';
    notification.style.display = 'block';

    setTimeout(() => {
        notification.style.display = 'none';
    }, 3000);
}

// Ajout des styles pour la notification
const style = document.createElement('style');
style.textContent = `
    .phase-notification {
        position: fixed;
        bottom: 20px;
        right: 20px;
        background: linear-gradient(135deg, var(--ctm-primary), #2a4a6a);
        color: white;
        padding: 1rem 1.5rem;
        border-radius: 12px;
        font-weight: 500;
        z-index: 1000;
        animation: slideIn 0.3s ease-out;
        box-shadow: var(--shadow-md);
        display: none;
    }

    @keyframes slideIn {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
`;
document.head.appendChild(style);

// Gestion du dark mode (optionnel)
let darkMode = false;
function toggleDarkMode() {
    darkMode = !darkMode;
    if (darkMode) {
        document.body.style.background = '#1a1a2e';
        document.body.style.color = '#eee';
    } else {
        document.body.style.background = 'var(--ctm-light)';
        document.body.style.color = '#2c3e50';
    }
}

// Statistiques animées
function animateNumbers() {
    const numbers = document.querySelectorAll('.stat-number');
    numbers.forEach(num => {
        const target = parseInt(num.textContent);
        let current = 0;
        const increment = target / 50;
        const timer = setInterval(() => {
            current += increment;
            if (current >= target) {
                num.textContent = target;
                clearInterval(timer);
            } else {
                num.textContent = Math.floor(current);
            }
        }, 20);
    });
}

// Lancer les animations au chargement
document.addEventListener('DOMContentLoaded', () => {
    renderTools();
    animateNumbers();

    // Observer pour les animations au scroll
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, observerOptions);

    document.querySelectorAll('section').forEach(section => {
        section.style.opacity = '0';
        section.style.transform = 'translateY(30px)';
        section.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
        observer.observe(section);
    });
});

// Console friendly message
console.log('%c🚀 LAB-NUMERIQUE-IA | CTM - Laboratoire de développement moderne', 'color: #d4af37; font-size: 16px; font-weight: bold;');
console.log('%cComprendre · Pratiquer · Documenter · Transmettre', 'color: #1a374d; font-size: 12px;');
