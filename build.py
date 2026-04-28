# build.py - Script d'assemblage professionnel
import os
import json
import shutil
from datetime import datetime

def create_directory_structure():
    """Crée l'arborescence complète du projet"""
    dirs = [
        'public_html/ctm-lab-num/assets/css',
        'public_html/ctm-lab-num/assets/js',
        'public_html/ctm-lab-num/assets/img',
        'public_html/ctm-lab-num/assets/data',
        'public_html/ctm-lab-num/assets/fonts'
    ]
    for d in dirs:
        os.makedirs(d, exist_ok=True)
    print("✓ Structure des dossiers créée")

def generate_html():
    """Génère la page HTML principale avec structure sémantique"""

    html_content = '''<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
    <meta name="description" content="LAB-NUMERIQUE-IA : Espace CTM dédié au développement moderne, à l'IA raisonnée et à la transmission des compétences numériques.">
    <meta name="keywords" content="CTM, intelligence artificielle, développement web, Git, GitHub, Python, documentation, formation">
    <meta name="author" content="Prof. Abderrahman El Hisse">
    <meta name="robots" content="index, follow">

    <!-- Open Graph / Social Media -->
    <meta property="og:type" content="website">
    <meta property="og:url" content="https://clprepas.com/ctm-lab-num/">
    <meta property="og:title" content="LAB-NUMERIQUE-IA | CTM">
    <meta property="og:description" content="Comprendre, pratiquer, documenter et transmettre la culture du développement moderne.">
    <meta property="og:image" content="https://clprepas.com/ctm-lab-num/assets/img/og-image.jpg">

    <!-- Twitter Card -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="LAB-NUMERIQUE-IA | CTM">
    <meta name="twitter:description" content="Espace CTM dédié au développement moderne, à l'IA et à la documentation numérique.">
    <meta name="twitter:image" content="https://clprepas.com/ctm-lab-num/assets/img/og-image.jpg">

    <!-- Canonical URL -->
    <link rel="canonical" href="https://clprepas.com/ctm-lab-num/">
    <link rel="icon" type="image/png" href="assets/img/favicon.png">

    <title>LAB-NUMERIQUE-IA | CTM - Laboratoire de développement moderne</title>

    <!-- Bootstrap 5.3 + Icons + Fonts -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link href="https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,300;14..32,400;14..32,500;14..32,600;14..32,700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">

    <!-- Custom CSS -->
    <link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
    <!-- Navigation -->
    <nav class="navbar navbar-expand-lg sticky-top">
        <div class="container">
            <a class="navbar-brand" href="#">
                <span class="brand-ctm">CTM</span>
                <span class="brand-lab">LAB-NUMÉRIQUE-IA</span>
            </a>
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarMain">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse" id="navbarMain">
                <ul class="navbar-nav ms-auto mb-2 mb-lg-0">
                    <li class="nav-item"><a class="nav-link" href="#vision">Vision</a></li>
                    <li class="nav-item"><a class="nav-link" href="#diagnostic">Diagnostic</a></li>
                    <li class="nav-item"><a class="nav-link" href="#methode">Méthode</a></li>
                    <li class="nav-item"><a class="nav-link" href="#outils">Outils</a></li>
                    <li class="nav-item"><a class="nav-link" href="#parcours">Parcours</a></li>
                    <li class="nav-item"><a class="nav-link" href="#microprojets">Projets</a></li>
                    <li class="nav-item"><a class="nav-link" href="#ressources">Ressources</a></li>
                </ul>
            </div>
        </div>
    </nav>

    <!-- Hero Section avec effet de gradient -->
    <header class="hero-section">
        <div class="hero-overlay"></div>
        <div class="container hero-container">
            <div class="row min-vh-100 align-items-center">
                <div class="col-lg-8 mx-auto text-center hero-content">
                    <span class="hero-badge">Laboratoire vivant</span>
                    <h1 class="hero-title">
                        LAB-<span class="gradient-text">NUMÉRIQUE</span>-IA
                    </h1>
                    <p class="hero-subtitle lead">
                        Comprendre · Pratiquer · Documenter · Transmettre
                    </p>
                    <p class="hero-description">
                        Transformer les outils en culture, en méthode et en autonomie.
                        Ne pas courir derrière les technologies — les dominer par la pratique raisonnée.
                    </p>
                    <div class="hero-buttons">
                        <a href="#methode" class="btn btn-primary btn-lg">Découvrir la méthode <i class="fas fa-arrow-right"></i></a>
                        <a href="#microprojets" class="btn btn-outline-light btn-lg">Explorer les projets</a>
                    </div>
                    <div class="hero-stats mt-5">
                        <div class="row g-4">
                            <div class="col-4">
                                <div class="stat-item">
                                    <div class="stat-number">90</div>
                                    <div class="stat-label">jours de roadmap</div>
                                </div>
                            </div>
                            <div class="col-4">
                                <div class="stat-item">
                                    <div class="stat-number">6+</div>
                                    <div class="stat-label">familles d'outils</div>
                                </div>
                            </div>
                            <div class="col-4">
                                <div class="stat-item">
                                    <div class="stat-number">4</div>
                                    <div class="stat-label">piliers CTM</div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </header>

    <main>
        <!-- Section Vision -->
        <section id="vision" class="section-vision">
            <div class="container">
                <div class="row justify-content-center">
                    <div class="col-lg-10">
                        <div class="section-header text-center">
                            <span class="section-badge">Pourquoi</span>
                            <h2>La vision CTM</h2>
                            <div class="section-divider"></div>
                        </div>
                        <div class="vision-card">
                            <p class="vision-quote">
                                <i class="fas fa-quote-left"></i>
                                LAB-NUMERIQUE-IA ne doit pas être réduit à un site web, à un blog ou à un ensemble d'outils.
                                Il représente une méthode de passage de la découverte technique vers une culture numérique maîtrisée.
                                <i class="fas fa-quote-right"></i>
                            </p>
                            <div class="row mt-5">
                                <div class="col-md-6">
                                    <div class="vision-card-item">
                                        <i class="fas fa-graduation-cap"></i>
                                        <h4>Apprentissage</h4>
                                        <p>Chaque outil est relié à un usage concret. Chaque concept devient une compétence vérifiable.</p>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="vision-card-item">
                                        <i class="fas fa-microchip"></i>
                                        <h4>Production</h4>
                                        <p>Des micro-projets complets, documentés et publiés. Des résultats visibles et mesurables.</p>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="vision-card-item">
                                        <i class="fas fa-book"></i>
                                        <h4>Documentation</h4>
                                        <p>Chaque expérimentation devient une trace. Chaque trace devient une méthode reproductible.</p>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="vision-card-item">
                                        <i class="fas fa-share-alt"></i>
                                        <h4>Transmission</h4>
                                        <p>La maîtrise est complète quand on peut expliquer à une autre personne.</p>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <!-- Section Diagnostic avec infographie interactive -->
        <section id="diagnostic" class="section-diagnostic">
            <div class="container">
                <div class="section-header text-center">
                    <span class="section-badge">Analyse CTM</span>
                    <h2>Inclusion accélérée & incubation active</h2>
                    <div class="section-divider"></div>
                </div>
                <div class="row g-5">
                    <div class="col-lg-6">
                        <div class="diagnostic-content">
                            <h3>La situation actuelle</h3>
                            <p>L'inclusion correspond à l'entrée dans l'écosystème. L'incubation correspond au travail intérieur par lequel cet écosystème devient méthode personnelle.</p>

                            <div class="diagnostic-tension">
                                <h4><i class="fas fa-exclamation-triangle"></i> Tension principale</h4>
                                <p>La vitesse des possibilités dépasse momentanément le rythme naturel d'intégration.</p>
                            </div>

                            <div class="diagnostic-risk">
                                <h4><i class="fas fa-bug"></i> Risque identifié</h4>
                                <p>Lancer trop de chantiers ouverts sans critères de clôture.</p>
                            </div>

                            <div class="diagnostic-response">
                                <h4><i class="fas fa-lightbulb"></i> Réponse CTM</h4>
                                <p>Créer des cycles courts, documentés et terminés. Transformer l'expérience en protocole reproductible.</p>
                            </div>
                        </div>
                    </div>
                    <div class="col-lg-6">
                        <!-- Infographie interactive -->
                        <div class="infographic-container">
                            <div class="infographic-title">Le cycle vertueux CTM</div>
                            <div class="cycle-wrapper">
                                <svg viewBox="0 0 400 400" class="cycle-svg">
                                    <circle cx="200" cy="200" r="150" fill="none" stroke="url(#gradient)" stroke-width="3" stroke-dasharray="8 8"/>
                                    <defs>
                                        <linearGradient id="gradient" x1="0%" y1="0%" x2="100%" y2="100%">
                                            <stop offset="0%" style="stop-color:#1a374d;stop-opacity:1" />
                                            <stop offset="100%" style="stop-color:#d4af37;stop-opacity:1" />
                                        </linearGradient>
                                    </defs>
                                    <g class="cycle-nodes">
                                        <circle cx="200" cy="50" r="35" class="node" data-phase="comprendre">
                                            <text x="200" y="55" text-anchor="middle" fill="white">Comprendre</text>
                                        </circle>
                                        <circle cx="320" cy="140" r="35" class="node" data-phase="pratiquer">
                                            <text x="320" y="145" text-anchor="middle" fill="white">Pratiquer</text>
                                        </circle>
                                        <circle cx="280" cy="320" r="35" class="node" data-phase="documenter">
                                            <text x="280" y="325" text-anchor="middle" fill="white">Documenter</text>
                                        </circle>
                                        <circle cx="120" cy="320" r="35" class="node" data-phase="transmettre">
                                            <text x="120" y="325" text-anchor="middle" fill="white">Transmettre</text>
                                        </circle>
                                        <circle cx="80" cy="140" r="35" class="node" data-phase="iterer">
                                            <text x="80" y="145" text-anchor="middle" fill="white">Itérer</text>
                                        </circle>
                                    </g>
                                    <g class="cycle-arrows">
                                        <path d="M 230 55 Q 280 55 300 100" marker-end="url(#arrowhead)"/>
                                        <path d="M 340 180 Q 340 250 300 290" marker-end="url(#arrowhead)"/>
                                        <path d="M 250 340 Q 200 370 150 340" marker-end="url(#arrowhead)"/>
                                        <path d="M 60 290 Q 20 220 60 180" marker-end="url(#arrowhead)"/>
                                        <defs>
                                            <marker id="arrowhead" markerWidth="10" markerHeight="7" refX="10" refY="3.5" orient="auto">
                                                <polygon points="0 0, 10 3.5, 0 7" fill="#d4af37"/>
                                            </marker>
                                        </defs>
                                    </g>
                                </svg>
                                <div class="infographic-legend">
                                    <div class="legend-item">Chaque phase produit la suivante</div>
                                    <div class="legend-item">Le cycle se répète avec profondeur croissante</div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <!-- Section Méthode -->
        <section id="methode" class="section-methode">
            <div class="container">
                <div class="section-header text-center">
                    <span class="section-badge">Doctrine CTM</span>
                    <h2>Quatre verbes pour guider l'action</h2>
                    <div class="section-divider"></div>
                </div>
                <div class="row g-4">
                    <div class="col-md-3">
                        <div class="methode-card">
                            <div class="methode-icon">
                                <i class="fas fa-brain"></i>
                            </div>
                            <h3>Comprendre</h3>
                            <p>Identifier le rôle exact d'un outil ou d'un concept.</p>
                            <div class="methode-example">
                                <small>Ex: Comprendre Git comme mémoire du projet</small>
                            </div>
                        </div>
                    </div>
                    <div class="col-md-3">
                        <div class="methode-card">
                            <div class="methode-icon">
                                <i class="fas fa-laptop-code"></i>
                            </div>
                            <h3>Pratiquer</h3>
                            <p>Réaliser un exercice court et vérifiable.</p>
                            <div class="methode-example">
                                <small>Ex: Créer une branche, modifier, commit</small>
                            </div>
                        </div>
                    </div>
                    <div class="col-md-3">
                        <div class="methode-card">
                            <div class="methode-icon">
                                <i class="fas fa-file-alt"></i>
                            </div>
                            <h3>Documenter</h3>
                            <p>Produire une trace utile et réutilisable.</p>
                            <div class="methode-example">
                                <small>Ex: Rédiger un README ou une fiche A4</small>
                            </div>
                        </div>
                    </div>
                    <div class="col-md-3">
                        <div class="methode-card">
                            <div class="methode-icon">
                                <i class="fas fa-chalkboard-teacher"></i>
                            </div>
                            <h3>Transmettre</h3>
                            <p>Transformer l'expérience en ressource pédagogique.</p>
                            <div class="methode-example">
                                <small>Ex: Publier un article ou animer une session</small>
                            </div>
                        </div>
                    </div>
                </div>
                <div class="methode-principle mt-5">
                    <div class="alert alert-custom">
                        <i class="fas fa-gem"></i>
                        <strong>Principe de maîtrise :</strong> Un outil n'est maîtrisé que lorsqu'il est utilisé dans un micro-projet, documenté clairement et expliqué à une autre personne.
                    </div>
                </div>
            </div>
        </section>

        <!-- Section Outils -->
        <section id="outils" class="section-outils">
            <div class="container">
                <div class="section-header text-center">
                    <span class="section-badge">Écosystème</span>
                    <h2>Carte des outils du développement moderne</h2>
                    <div class="section-divider"></div>
                </div>
                <div class="tools-filter">
                    <button class="btn btn-filter active" data-filter="all">Tous</button>
                    <button class="btn btn-filter" data-filter="editeur">Éditeur</button>
                    <button class="btn btn-filter" data-filter="versioning">Versioning</button>
                    <button class="btn btn-filter" data-filter="collaboration">Collaboration</button>
                    <button class="btn btn-filter" data-filter="langage">Langage</button>
                    <button class="btn btn-filter" data-filter="frontend">Frontend</button>
                    <button class="btn btn-filter" data-filter="ia">IA</button>
                </div>
                <div class="row g-4" id="tools-container">
                    <!-- Les outils seront chargés dynamiquement via JS -->
                </div>
            </div>
        </section>

        <!-- Section Parcours -->
        <section id="parcours" class="section-parcours">
            <div class="container">
                <div class="section-header text-center">
                    <span class="section-badge">Feuille de route</span>
                    <h2>Parcours 90 jours</h2>
                    <div class="section-divider"></div>
                </div>
                <div class="timeline">
                    <div class="timeline-item">
                        <div class="timeline-dot"></div>
                        <div class="timeline-date">Jours 1-15</div>
                        <div class="timeline-content">
                            <h4>Stabiliser la vision</h4>
                            <p>Cartographie outils, liste des chantiers, arborescence V1</p>
                        </div>
                    </div>
                    <div class="timeline-item">
                        <div class="timeline-dot"></div>
                        <div class="timeline-date">Jours 16-30</div>
                        <div class="timeline-content">
                            <h4>Créer la page publique</h4>
                            <p>index.html, style.css, app.js, meta.json</p>
                        </div>
                    </div>
                    <div class="timeline-item">
                        <div class="timeline-dot"></div>
                        <div class="timeline-date">Jours 31-45</div>
                        <div class="timeline-content">
                            <h4>Ajouter les données</h4>
                            <p>tools.json, faq.json, documents.json, microprojets.json</p>
                        </div>
                    </div>
                    <div class="timeline-item">
                        <div class="timeline-dot"></div>
                        <div class="timeline-date">Jours 46-60</div>
                        <div class="timeline-content">
                            <h4>Documenter les micro-projets</h4>
                            <p>Fiches projets + journal de bord</p>
                        </div>
                    </div>
                    <div class="timeline-item">
                        <div class="timeline-dot"></div>
                        <div class="timeline-date">Jours 61-75</div>
                        <div class="timeline-content">
                            <h4>Backend PHP léger</h4>
                            <p>Endpoints API + tests</p>
                        </div>
                    </div>
                    <div class="timeline-item">
                        <div class="timeline-dot"></div>
                        <div class="timeline-date">Jours 76-90</div>
                        <div class="timeline-content">
                            <h4>Préparer l'automatisation</h4>
                            <p>CI/CD, script validation, GitHub Actions</p>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <!-- Section Micro-projets -->
        <section id="microprojets" class="section-microprojets">
            <div class="container">
                <div class="section-header text-center">
                    <span class="section-badge">Réalisations</span>
                    <h2>Micro-projets prioritaires</h2>
                    <div class="section-divider"></div>
                </div>
                <div class="row g-4">
                    <div class="col-md-4">
                        <div class="project-card">
                            <div class="project-icon">
                                <i class="fas fa-globe"></i>
                            </div>
                            <h3>Page référence V1</h3>
                            <p>Publier clprepas.com/ctm-lab-num/ avec page accessible, responsive et SEO propre</p>
                            <div class="project-status status-completed">
                                <i class="fas fa-check-circle"></i> Livrable : Page publiée
                            </div>
                        </div>
                    </div>
                    <div class="col-md-4">
                        <div class="project-card">
                            <div class="project-icon">
                                <i class="fab fa-git-alt"></i>
                            </div>
                            <h3>Fiche outil Git</h3>
                            <p>Expliquer Git par un cas CTM avec fiche claire, exercice et captures</p>
                            <div class="project-status status-progress">
                                <i class="fas fa-spinner fa-spin"></i> En cours
                            </div>
                        </div>
                    </div>
                    <div class="col-md-4">
                        <div class="project-card">
                            <div class="project-icon">
                                <i class="fas fa-code"></i>
                            </div>
                            <h3>Script de validation JSON</h3>
                            <p>Contrôler les fichiers data avant publication</p>
                            <div class="project-status status-progress">
                                <i class="fas fa-spinner fa-spin"></i> En cours
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <!-- Section Ressources -->
        <section id="ressources" class="section-ressources">
            <div class="container">
                <div class="section-header text-center">
                    <span class="section-badge">Bibliothèque</span>
                    <h2>Ressources téléchargeables</h2>
                    <div class="section-divider"></div>
                </div>
                <div class="row g-4">
                    <div class="col-md-6">
                        <div class="ressource-card">
                            <i class="fas fa-file-word"></i>
                            <div class="ressource-info">
                                <h4>Dossier complet - Protocole d'incubation active</h4>
                                <p>Version Word - 24 pages</p>
                                <a href="#" class="btn-download"><i class="fas fa-download"></i> Télécharger</a>
                            </div>
                        </div>
                    </div>
                    <div class="col-md-6">
                        <div class="ressource-card">
                            <i class="fas fa-file-pdf"></i>
                            <div class="ressource-info">
                                <h4>Checklist de démarrage</h4>
                                <p>PDF - 2 pages</p>
                                <a href="#" class="btn-download"><i class="fas fa-download"></i> Télécharger</a>
                            </div>
                        </div>
                    </div>
                    <div class="col-md-6">
                        <div class="ressource-card">
                            <i class="fas fa-file-alt"></i>
                            <div class="ressource-info">
                                <h4>Template fiche outil</h4>
                                <p>Word/PDF - Modèle réutilisable</p>
                                <a href="#" class="btn-download"><i class="fas fa-download"></i> Télécharger</a>
                            </div>
                        </div>
                    </div>
                    <div class="col-md-6">
                        <div class="ressource-card">
                            <i class="fas fa-code-branch"></i>
                            <div class="ressource-info">
                                <h4>Guide Git pour CTM</h4>
                                <p>PDF - 8 pages</p>
                                <a href="#" class="btn-download"><i class="fas fa-download"></i> Télécharger</a>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <!-- Section FAQ -->
        <section class="section-faq">
            <div class="container">
                <div class="section-header text-center">
                    <span class="section-badge">Questions fréquentes</span>
                    <h2>FAQ interactive</h2>
                    <div class="section-divider"></div>
                </div>
                <div class="row justify-content-center">
                    <div class="col-lg-8">
                        <div class="accordion" id="faqAccordion">
                            <div class="accordion-item">
                                <h2 class="accordion-header">
                                    <button class="accordion-button" type="button" data-bs-toggle="collapse" data-bs-target="#faq1">
                                        <i class="fas fa-question-circle"></i> Pourquoi un laboratoire numérique CTM ?
                                    </button>
                                </h2>
                                <div id="faq1" class="accordion-collapse collapse show" data-bs-parent="#faqAccordion">
                                    <div class="accordion-body">
                                        Pour transformer la découverte technique en culture numérique maîtrisée. L'IA accélère l'exposition aux outils, le laboratoire offre une méthode pour canaliser cette énergie et produire des connaissances transmissibles.
                                    </div>
                                </div>
                            </div>
                            <div class="accordion-item">
                                <h2 class="accordion-header">
                                    <button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#faq2">
                                        <i class="fas fa-question-circle"></i> Quelle est la différence entre inclusion et incubation ?
                                    </button>
                                </h2>
                                <div id="faq2" class="accordion-collapse collapse" data-bs-parent="#faqAccordion">
                                    <div class="accordion-body">
                                        L'inclusion est l'entrée rapide dans l'écosystème des outils. L'incubation est le travail d'assimilation progressive où les outils commencent à s'organiser en système personnel. Le laboratoire facilite ce passage.
                                    </div>
                                </div>
                            </div>
                            <div class="accordion-item">
                                <h2 class="accordion-header">
                                    <button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#faq3">
                                        <i class="fas fa-question-circle"></i> Comment contribuer au LAB-NUMERIQUE-IA ?
                                    </button>
                                </h2>
                                <div id="faq3" class="accordion-collapse collapse" data-bs-parent="#faqAccordion">
                                    <div class="accordion-body">
                                        En proposant des micro-projets documentés, en partageant vos fiches outils, ou en participant aux sessions de transmission CTM. Contactez le porteur du projet pour plus d'informations.
                                    </div>
                                </div>
                            </div>
                            <div class="accordion-item">
                                <h2 class="accordion-header">
                                    <button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#faq4">
                                        <i class="fas fa-question-circle"></i> Quels prérequis techniques ?
                                    </button>
                                </h2>
                                <div id="faq4" class="accordion-collapse collapse" data-bs-parent="#faqAccordion">
                                    <div class="accordion-body">
                                        Une curiosité technique et la volonté de documenter. Les parcours sont progressifs : débuter par HTML/CSS, puis Git, Python, et enfin les automatisations. Le laboratoire guide chaque étape.
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    </main>

    <!-- Footer -->
    <footer class="footer">
        <div class="container">
            <div class="row">
                <div class="col-md-4">
                    <div class="footer-brand">
                        <span class="brand-ctm">CTM</span>
                        <span class="brand-lab">LAB-NUMÉRIQUE-IA</span>
                    </div>
                    <p class="footer-description">
                        Comprendre, pratiquer, documenter et transmettre la culture du développement moderne.
                    </p>
                </div>
                <div class="col-md-4">
                    <h5>Liens rapides</h5>
                    <ul class="footer-links">
                        <li><a href="#vision">Vision</a></li>
                        <li><a href="#methode">Méthode</a></li>
                        <li><a href="#outils">Outils</a></li>
                        <li><a href="#parcours">Parcours</a></li>
                    </ul>
                </div>
                <div class="col-md-4">
                    <h5>Contact</h5>
                    <p><i class="fas fa-envelope"></i> Prof. Abderrahman El Hisse</p>
                    <p><i class="fas fa-globe"></i> clprepas.com/ctm-lab-num/</p>
                    <p><i class="far fa-copyright"></i> CTM 2026 - Tous droits réservés</p>
                </div>
            </div>
            <div class="footer-bottom">
                <p>Laboratoire vivant - Documentation ouverte et transmissible</p>
            </div>
        </div>
    </footer>

    <!-- Scripts -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    <script src="assets/js/app.js"></script>
</body>
</html>'''

    with open('public_html/ctm-lab-num/index.html', 'w', encoding='utf-8') as f:
        f.write(html_content)
    print("✓ index.html généré")

def generate_css():
    """Génère le CSS personnalisé"""
    css_content = '''/* ========================================
   LAB-NUMERIQUE-IA - STYLES PROFESSIONNELS
   ======================================== */

:root {
    --ctm-primary: #1a374d;
    --ctm-secondary: #d4af37;
    --ctm-dark: #0a1a2a;
    --ctm-light: #f5f5f0;
    --ctm-gold: #c5a028;
    --ctm-gold-light: #e8d5a3;
    --gradient-primary: linear-gradient(135deg, var(--ctm-primary) 0%, #2a4a6a 100%);
    --gradient-gold: linear-gradient(135deg, var(--ctm-secondary) 0%, var(--ctm-gold) 100%);
    --shadow-sm: 0 4px 12px rgba(0,0,0,0.08);
    --shadow-md: 0 8px 24px rgba(0,0,0,0.12);
    --shadow-lg: 0 16px 40px rgba(0,0,0,0.16);
}

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Inter', sans-serif;
    color: #2c3e50;
    background: var(--ctm-light);
    line-height: 1.6;
    scroll-behavior: smooth;
}

/* Typographie */
h1, h2, h3, h4, h5, h6 {
    font-weight: 700;
    letter-spacing: -0.02em;
}

.gradient-text {
    background: var(--gradient-gold);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
}

/* Navigation */
.navbar {
    background: rgba(26, 55, 77, 0.98);
    backdrop-filter: blur(10px);
    padding: 1rem 0;
    transition: all 0.3s ease;
    box-shadow: var(--shadow-sm);
}

.navbar-brand {
    font-size: 1.3rem;
    font-weight: 700;
}

.brand-ctm {
    color: var(--ctm-secondary);
}

.brand-lab {
    color: white;
    margin-left: 0.5rem;
}

.nav-link {
    color: rgba(255,255,255,0.85) !important;
    font-weight: 500;
    transition: all 0.3s ease;
    margin: 0 0.25rem;
    padding: 0.5rem 1rem !important;
    border-radius: 8px;
}

.nav-link:hover {
    color: var(--ctm-secondary) !important;
    background: rgba(255,255,255,0.08);
}

/* Hero Section */
.hero-section {
    position: relative;
    background: linear-gradient(135deg, var(--ctm-dark) 0%, var(--ctm-primary) 100%);
    overflow: hidden;
}

.hero-overlay {
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background-image: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" opacity="0.05"><path fill="none" d="M20,20 L80,20 M20,40 L80,40 M20,60 L80,60 M20,80 L80,80 M40,20 L40,80 M60,20 L60,80" stroke="white" stroke-width="1"/><circle cx="50" cy="50" r="30" stroke="white" stroke-width="0.5" fill="none"/></svg>');
    background-repeat: repeat;
}

.hero-container {
    position: relative;
    z-index: 2;
}

.hero-badge {
    display: inline-block;
    background: rgba(212, 175, 55, 0.2);
    color: var(--ctm-secondary);
    padding: 0.5rem 1rem;
    border-radius: 40px;
    font-size: 0.85rem;
    font-weight: 600;
    margin-bottom: 2rem;
    backdrop-filter: blur(4px);
}

.hero-title {
    font-size: 4rem;
    font-weight: 800;
    color: white;
    margin-bottom: 1rem;
}

.hero-subtitle {
    color: rgba(255,255,255,0.95);
    font-size: 1.5rem;
    font-weight: 500;
    margin-bottom: 1.5rem;
}

.hero-description {
    color: rgba(255,255,255,0.8);
    font-size: 1.1rem;
    max-width: 700px;
    margin: 0 auto 2rem;
}

.hero-buttons .btn {
    margin: 0.5rem;
    padding: 0.8rem 2rem;
    border-radius: 50px;
    font-weight: 600;
    transition: all 0.3s ease;
}

.btn-primary {
    background: var(--gradient-gold);
    border: none;
    color: var(--ctm-dark);
}

.btn-primary:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(212,175,55,0.3);
}

.btn-outline-light:hover {
    background: rgba(255,255,255,0.1);
    transform: translateY(-2px);
}

.hero-stats {
    border-top: 1px solid rgba(255,255,255,0.2);
    padding-top: 2rem;
    margin-top: 2rem;
}

.stat-number {
    font-size: 2.5rem;
    font-weight: 800;
    color: var(--ctm-secondary);
}

.stat-label {
    color: rgba(255,255,255,0.7);
    font-size: 0.9rem;
}

/* Sections communes */
.section-header {
    margin-bottom: 3rem;
}

.section-badge {
    display: inline-block;
    background: var(--gradient-gold);
    color: var(--ctm-dark);
    padding: 0.3rem 1rem;
    border-radius: 30px;
    font-size: 0.8rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 1rem;
}

.section-header h2 {
    font-size: 2.5rem;
    color: var(--ctm-primary);
    margin-bottom: 1rem;
}

.section-divider {
    width: 60px;
    height: 3px;
    background: var(--gradient-gold);
    margin: 1rem auto;
}

section {
    padding: 80px 0;
}

/* Vision section */
.section-vision {
    background: white;
}

.vision-card {
    background: linear-gradient(135deg, #f8f9fa 0%, white 100%);
    border-radius: 24px;
    padding: 3rem;
    box-shadow: var(--shadow-sm);
}

.vision-quote {
    font-size: 1.2rem;
    font-style: italic;
    color: var(--ctm-primary);
    text-align: center;
    padding: 1rem 2rem;
    background: rgba(26,55,77,0.05);
    border-radius: 16px;
    margin-bottom: 2rem;
}

.vision-quote i {
    color: var(--ctm-secondary);
    margin: 0 0.5rem;
}

.vision-card-item {
    text-align: center;
    padding: 1.5rem;
}

.vision-card-item i {
    font-size: 2.5rem;
    color: var(--ctm-secondary);
    margin-bottom: 1rem;
}

.vision-card-item h4 {
    color: var(--ctm-primary);
    margin-bottom: 0.5rem;
}

/* Diagnostic section */
.section-diagnostic {
    background: linear-gradient(135deg, var(--ctm-primary) 0%, #1a3a50 100%);
    color: white;
}

.section-diagnostic .section-header h2 {
    color: white;
}

.diagnostic-content h3 {
    font-size: 1.8rem;
    margin-bottom: 1rem;
}

.diagnostic-tension, .diagnostic-risk, .diagnostic-response {
    background: rgba(255,255,255,0.08);
    border-radius: 16px;
    padding: 1.2rem;
    margin: 1rem 0;
    backdrop-filter: blur(4px);
}

.diagnostic-tension h4 i, .diagnostic-risk h4 i, .diagnostic-response h4 i {
    color: var(--ctm-secondary);
    margin-right: 0.5rem;
}

/* Infographie */
.infographic-container {
    background: rgba(255,255,255,0.05);
    border-radius: 24px;
    padding: 1.5rem;
    backdrop-filter: blur(8px);
}

.infographic-title {
    text-align: center;
    font-size: 1.2rem;
    font-weight: 600;
    margin-bottom: 1rem;
    color: var(--ctm-secondary);
}

.cycle-wrapper {
    text-align: center;
}

.cycle-svg {
    max-width: 100%;
    height: auto;
}

.node {
    fill: var(--ctm-secondary);
    cursor: pointer;
    transition: all 0.3s ease;
}

.node:hover {
    fill: #c5a028;
    transform: scale(1.05);
    filter: drop-shadow(0 4px 8px rgba(0,0,0,0.3));
}

.node text {
    font-size: 10px;
    font-weight: 600;
    dominant-baseline: middle;
}

.infographic-legend {
    margin-top: 1rem;
}

.legend-item {
    font-size: 0.85rem;
    color: rgba(255,255,255,0.8);
    margin: 0.3rem 0;
}

/* Méthode cards */
.methode-card {
    background: white;
    border-radius: 20px;
    padding: 2rem;
    text-align: center;
    transition: all 0.3s ease;
    height: 100%;
    box-shadow: var(--shadow-sm);
}

.methode-card:hover {
    transform: translateY(-5px);
    box-shadow: var(--shadow-md);
}

.methode-icon {
    width: 70px;
    height: 70px;
    background: linear-gradient(135deg, var(--ctm-primary), #2a4a6a);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 0 auto 1rem;
}

.methode-icon i {
    font-size: 2rem;
    color: var(--ctm-secondary);
}

.methode-card h3 {
    color: var(--ctm-primary);
    margin-bottom: 0.75rem;
}

.methode-example {
    margin-top: 1rem;
    padding-top: 0.75rem;
    border-top: 1px solid rgba(0,0,0,0.08);
    font-size: 0.85rem;
    color: #666;
}

.alert-custom {
    background: linear-gradient(135deg, #e8f4f8, white);
    border-left: 4px solid var(--ctm-secondary);
    border-radius: 12px;
    padding: 1.2rem;
}

.alert-custom i {
    color: var(--ctm-secondary);
    margin-right: 0.5rem;
}

/* Filters outils */
.tools-filter {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 0.5rem;
    margin-bottom: 2rem;
}

.btn-filter {
    background: white;
    border: 2px solid #e0e0e0;
    padding: 0.5rem 1.2rem;
    border-radius: 40px;
    font-weight: 500;
    transition: all 0.3s ease;
}

.btn-filter:hover, .btn-filter.active {
    background: var(--ctm-primary);
    border-color: var(--ctm-primary);
    color: white;
}

.tool-card {
    background: white;
    border-radius: 16px;
    padding: 1.5rem;
    transition: all 0.3s ease;
    height: 100%;
    box-shadow: var(--shadow-sm);
}

.tool-card:hover {
    transform: translateY(-4px);
    box-shadow: var(--shadow-md);
}

.tool-icon {
    width: 48px;
    height: 48px;
    background: rgba(26,55,77,0.1);
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 1rem;
}

.tool-icon i {
    font-size: 1.5rem;
    color: var(--ctm-primary);
}

.tool-card h4 {
    color: var(--ctm-primary);
    margin-bottom: 0.5rem;
}

.tool-badge {
    display: inline-block;
    background: var(--ctm-secondary);
    color: var(--ctm-dark);
    padding: 0.2rem 0.6rem;
    border-radius: 20px;
    font-size: 0.7rem;
    font-weight: 600;
    margin-bottom: 0.75rem;
}

/* Timeline */
.timeline {
    position: relative;
    padding: 1rem 0;
}

.timeline::before {
    content: '';
    position: absolute;
    left: 50%;
    transform: translateX(-50%);
    width: 2px;
    height: 100%;
    background: linear-gradient(to bottom, var(--ctm-secondary), var(--ctm-primary));
}

.timeline-item {
    position: relative;
    margin-bottom: 2rem;
}

.timeline-dot {
    position: absolute;
    left: 50%;
    transform: translateX(-50%);
    width: 16px;
    height: 16px;
    background: var(--ctm-secondary);
    border-radius: 50%;
    border: 3px solid white;
    box-shadow: 0 0 0 3px var(--ctm-secondary);
}

.timeline-date {
    position: absolute;
    width: 120px;
    text-align: right;
    top: 0;
    font-weight: 700;
    color: var(--ctm-primary);
}

.timeline-item:nth-child(odd) .timeline-date {
    left: calc(50% - 150px);
}

.timeline-item:nth-child(even) .timeline-date {
    left: calc(50% + 30px);
    text-align: left;
}

.timeline-content {
    width: 45%;
    background: white;
    border-radius: 16px;
    padding: 1.2rem;
    box-shadow: var(--shadow-sm);
}

.timeline-item:nth-child(odd) .timeline-content {
    margin-left: auto;
    margin-right: 55%;
}

.timeline-item:nth-child(even) .timeline-content {
    margin-right: auto;
    margin-left: 55%;
}

/* Project cards */
.project-card {
    background: white;
    border-radius: 20px;
    padding: 1.8rem;
    text-align: center;
    transition: all 0.3s ease;
    height: 100%;
    box-shadow: var(--shadow-sm);
}

.project-card:hover {
    transform: translateY(-5px);
    box-shadow: var(--shadow-md);
}

.project-icon {
    width: 64px;
    height: 64px;
    background: linear-gradient(135deg, var(--ctm-primary), #2a4a6a);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 0 auto 1rem;
}

.project-icon i {
    font-size: 1.8rem;
    color: var(--ctm-secondary);
}

.project-status {
    margin-top: 1rem;
    font-size: 0.85rem;
    font-weight: 600;
}

.status-completed {
    color: #28a745;
}

.status-progress {
    color: var(--ctm-secondary);
}

/* Ressources */
.ressource-card {
    background: white;
    border-radius: 12px;
    padding: 1rem;
    display: flex;
    align-items: center;
    gap: 1rem;
    transition: all 0.3s ease;
    box-shadow: var(--shadow-sm);
}

.ressource-card:hover {
    transform: translateY(-3px);
    box-shadow: var(--shadow-md);
}

.ressource-card i {
    font-size: 2rem;
    color: var(--ctm-primary);
}

.btn-download {
    display: inline-flex;
    align-items: center;
    gap: 0.3rem;
    background: var(--ctm-primary);
    color: white;
    padding: 0.3rem 0.8rem;
    border-radius: 20px;
    text-decoration: none;
    font-size: 0.8rem;
    transition: all 0.3s ease;
}

.btn-download:hover {
    background: var(--ctm-secondary);
    color: var(--ctm-dark);
}

/* FAQ Accordion */
.accordion-item {
    border: none;
    margin-bottom: 1rem;
    border-radius: 12px !important;
    overflow: hidden;
    box-shadow: var(--shadow-sm);
}

.accordion-button {
    background: white;
    font-weight: 600;
    color: var(--ctm-primary);
    padding: 1.2rem;
}

.accordion-button:not(.collapsed) {
    background: var(--ctm-primary);
    color: white;
}

.accordion-button i {
    margin-right: 0.75rem;
}

/* Footer */
.footer {
    background: var(--ctm-dark);
    color: rgba(255,255,255,0.7);
    padding: 3rem 0 1.5rem;
}

.footer-brand {
    font-size: 1.5rem;
    font-weight: 700;
    margin-bottom: 1rem;
}

.footer-brand .brand-ctm {
    color: var(--ctm-secondary);
}

.footer-brand .brand-lab {
    color: white;
}

.footer h5 {
    color: white;
    margin-bottom: 1rem;
}

.footer-links {
    list-style: none;
    padding: 0;
}

.footer-links li {
    margin-bottom: 0.5rem;
}

.footer-links a {
    color: rgba(255,255,255,0.7);
    text-decoration: none;
    transition: color 0.3s ease;
}

.footer-links a:hover {
    color: var(--ctm-secondary);
}

.footer-bottom {
    text-align: center;
    padding-top: 2rem;
    margin-top: 2rem;
    border-top: 1px solid rgba(255,255,255,0.1);
    font-size: 0.85rem;
}

/* Responsive */
@media (max-width: 768px) {
    .hero-title {
        font-size: 2.2rem;
    }

    .hero-subtitle {
        font-size: 1.1rem;
    }

    .section-header h2 {
        font-size: 1.8rem;
    }

    .vision-card {
        padding: 1.5rem;
    }

    .timeline::before {
        left: 20px;
    }

    .timeline-dot {
        left: 20px;
    }

    .timeline-date {
        position: relative;
        width: auto;
        text-align: left;
        margin-left: 40px;
        margin-bottom: 0.5rem;
    }

    .timeline-item:nth-child(odd) .timeline-date,
    .timeline-item:nth-child(even) .timeline-date {
        left: auto;
    }

    .timeline-content {
        width: calc(100% - 40px);
        margin-left: 40px !important;
    }

    .tools-filter {
        gap: 0.3rem;
    }

    .btn-filter {
        padding: 0.3rem 0.8rem;
        font-size: 0.8rem;
    }
}

/* Animations */
@keyframes fadeInUp {
    from {
        opacity: 0;
        transform: translateY(30px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

section {
    animation: fadeInUp 0.6s ease-out;
}
'''

    with open('public_html/ctm-lab-num/assets/css/style.css', 'w', encoding='utf-8') as f:
        f.write(css_content)
    print("✓ style.css généré")

def generate_js():
    """Génère le JavaScript interactif"""
    js_content = '''// ========================================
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
        'comprendre': '🔍 Comprendre : Identifier le rôle exact de l\'outil ou du concept. Analyser avant d\'agir.',
        'pratiquer': '⚙️ Pratiquer : Réaliser un exercice court et vérifiable. L\'action concrète.',
        'documenter': '📝 Documenter : Produire une trace utile et réutilisable. La mémoire du projet.',
        'transmettre': '📢 Transmettre : Expliquer à une autre personne. La maîtrise confirmée.',
        'iterer': '🔄 Itérer : Recommencer le cycle avec plus de profondeur. L\'amélioration continue.'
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
'''

    with open('public_html/ctm-lab-num/assets/js/app.js', 'w', encoding='utf-8') as f:
        f.write(js_content)
    print("✓ app.js généré")

def generate_data_files():
    """Génère les fichiers JSON de données"""

    # tools.json
    tools_json = {
        "tools": [
            {"id": "vscode", "nom": "VS Code", "famille": "Éditeur", "niveau": "débutant", "role": "Centre de travail : fichiers, terminal, Git, extensions", "usage_ctm": "Éditeur principal pour tous les fichiers du LAB"},
            {"id": "git", "nom": "Git", "famille": "Versioning", "niveau": "débutant", "role": "Mémoire du projet, historique, branches", "usage_ctm": "Traçabilité complète des articles et scripts"},
            {"id": "github", "nom": "GitHub", "famille": "Collaboration", "niveau": "débutant", "role": "Dépôts, issues, pull requests", "usage_ctm": "Organisation et suivi des micro-projets"},
            {"id": "python", "nom": "Python", "famille": "Langage", "niveau": "intermédiaire", "role": "Automatisation, scripts, génération", "usage_ctm": "Scripts de validation et génération de docs"},
            {"id": "html-css-js", "nom": "HTML/CSS/JS", "famille": "Frontend", "niveau": "débutant", "role": "Pages publiques, interactions", "usage_ctm": "Interface du blog et des outils"},
            {"id": "ia", "nom": "IA Assistants", "famille": "IA", "niveau": "débutant", "role": "Aide à la conception et documentation", "usage_ctm": "Génération et correction de contenu"}
        ]
    }

    with open('public_html/ctm-lab-num/assets/data/tools.json', 'w', encoding='utf-8') as f:
        json.dump(tools_json, f, ensure_ascii=False, indent=2)

    # microprojets.json
    microprojets_json = {
        "microprojets": [
            {"titre": "Page référence V1", "objectif": "Publier clprepas.com/ctm-lab-num/", "statut": "terminé", "resultat": "Page accessible et responsive"},
            {"titre": "Fiche outil Git", "objectif": "Expliquer Git par un cas CTM", "statut": "en cours", "resultat": "Fiche + exercice + captures"},
            {"titre": "Script de validation JSON", "objectif": "Contrôler les fichiers data", "statut": "en cours", "resultat": "Script Python fonctionnel"}
        ]
    }

    with open('public_html/ctm-lab-num/assets/data/microprojets.json', 'w', encoding='utf-8') as f:
        json.dump(microprojets_json, f, ensure_ascii=False, indent=2)

    # journal.json
    journal_json = {
        "entries": [
            {"date": "2026-04-01", "event": "Création du dossier de référence", "type": "decision"},
            {"date": "2026-04-02", "event": "Validation de l'architecture frontend", "type": "decision"},
            {"date": "2026-04-03", "event": "Correction des liens canoniques", "type": "correction"}
        ]
    }

    with open('public_html/ctm-lab-num/assets/data/journal.json', 'w', encoding='utf-8') as f:
        json.dump(journal_json, f, ensure_ascii=False, indent=2)

    print("✓ Fichiers JSON générés")

def generate_readme():
    """Génère le README de déploiement"""
    readme_content = """# LAB-NUMERIQUE-IA | CTM

Projet CTM de laboratoire numérique, d’intelligence artificielle, de documentation et de transmission."""

## Objectif

"""Comprendre, pratiquer, documenter et transmettre.
"""
if __name__ == "__main__":
    print("Démarrage du build CTM LAB-NUMERIQUE-IA...")

    create_directory_structure()
    generate_html()
    generate_css()
    generate_js()
    generate_data_files()

    print("Build terminé avec succès.")
    print("Dossier généré : public_html/ctm-lab-num/")
## Déploiement du laboratoire numérique

### Structure du projet
