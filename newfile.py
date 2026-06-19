```html
<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Demmy | Premium Python & Flask Developer Portfolio</title>
    <!-- Tailwind CSS CDN -->
    <script src="https://cdn.tailwindcss.com"></script>
    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
    <!-- Lucide Icons -->
    <script src="https://unpkg.com/lucide@latest"></script>
    
    <script>
        tailwind.config = {
            theme: {
                extend: {
                    fontFamily: {
                        sans: ['Plus Jakarta Sans', 'sans-serif'],
                        heading: ['Space Grotesk', 'sans-serif'],
                    },
                    animation: {
                        'pulse-slow': 'pulse 8s cubic-bezier(0.4, 0, 0.6, 1) infinite',
                        'float': 'float 6s ease-in-out infinite',
                    },
                    keyframes: {
                        float: {
                            '0%, 100%': { transform: 'translateY(0px) rotate(0deg)' },
                            '50%': { transform: 'translateY(-12px) rotate(1deg)' },
                        }
                    }
                }
            }
        }
    </script>
    <style>
        .glass-card {
            background: rgba(13, 18, 33, 0.45);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border: 1px solid rgba(255, 255, 255, 0.08);
        }
        .glass-nav {
            background: rgba(7, 10, 19, 0.75);
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            border-bottom: 1px solid rgba(255, 255, 255, 0.05);
        }
        .text-gradient-primary {
            background: linear-gradient(135deg, #6366f1 0%, #a855f7 50%, #ec4899 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .reveal {
            opacity: 0;
            transform: translateY(24px);
            transition: all 0.8s cubic-bezier(0.16, 1, 0.3, 1);
        }
        .reveal.active {
            opacity: 1;
            transform: translateY(0);
        }
        /* Custom Scrollbar for App Previews */
        .preview-scroll::-webkit-scrollbar {
            width: 4px;
        }
        .preview-scroll::-webkit-scrollbar-track {
            background: rgba(255,255,255,0.02);
        }
        .preview-scroll::-webkit-scrollbar-thumb {
            background: rgba(255,255,255,0.1);
            border-radius: 10px;
        }
    </style>
</head>
<body class="bg-[#070a13] text-gray-100 font-sans antialiased selection:bg-indigo-500 selection:text-white overflow-x-hidden">

    <!-- Decorative Dynamic Glow Ambient Layers -->
    <div class="absolute top-0 left-1/4 w-[40rem] h-[40rem] bg-indigo-600/10 rounded-full blur-[140px] pointer-events-none animate-pulse-slow"></div>
    <div class="absolute top-[35%] right-10 w-[30rem] h-[30rem] bg-purple-600/10 rounded-full blur-[140px] pointer-events-none animate-pulse-slow"></div>
    <div class="absolute bottom-[20%] left-10 w-[35rem] h-[35rem] bg-blue-600/10 rounded-full blur-[140px] pointer-events-none animate-pulse-slow"></div>

    <!-- Top Navigation Bar -->
    <nav class="fixed top-0 left-0 right-0 z-50 glass-nav transition-all duration-300" id="navbar">
        <div class="max-w-7xl mx-auto px-6 h-20 flex items-center justify-between">
            <a href="#" class="font-heading text-xl font-bold tracking-tight text-white flex items-center gap-2.5 group">
                <div class="w-9 h-9 rounded-xl bg-gradient-to-tr from-indigo-500 to-purple-600 flex items-center justify-center shadow-lg shadow-indigo-500/20 group-hover:scale-105 transition-all">
                    <span class="text-sm font-black text-white">D</span>
                </div>
                <span>Demmy<span class="text-indigo-500">.</span></span>
            </a>

            <div class="hidden md:flex items-center gap-8 text-sm font-medium text-gray-300">
                <a href="#about" class="hover:text-white transition-colors">About</a>
                <a href="#services" class="hover:text-white transition-colors">Services</a>
                <a href="#skills" class="hover:text-white transition-colors">Skills</a>
                <a href="#projects" class="hover:text-white transition-colors">Projects</a>
                <a href="#why-me" class="hover:text-white transition-colors">Why Me</a>
            </div>

            <div class="flex items-center gap-4">
                <a href="#contact" class="hidden sm:inline-flex px-5 py-2.5 rounded-xl bg-white/5 hover:bg-white/10 text-white text-sm font-medium border border-white/10 transition-all">
                    Let's Connect
                </a>
                <button id="menu-btn" class="p-2.5 rounded-xl bg-white/5 border border-white/10 md:hidden hover:bg-white/10 transition-colors">
                    <i data-lucide="menu" class="w-5 h-5 text-gray-200" id="menu-icon"></i>
                </button>
            </div>
        </div>
    </nav>

    <!-- Mobile Drawer Menu -->
    <div id="mobile-menu" class="fixed inset-0 z-40 bg-[#070a13]/95 backdrop-blur-xl flex flex-col justify-center items-center gap-8 md:hidden opacity-0 pointer-events-none transition-all duration-300">
        <a href="#about" class="text-2xl font-heading font-medium text-gray-300 hover:text-white">About</a>
        <a href="#services" class="text-2xl font-heading font-medium text-gray-300 hover:text-white">Services</a>
        <a href="#skills" class="text-2xl font-heading font-medium text-gray-300 hover:text-white">Skills</a>
        <a href="#projects" class="text-2xl font-heading font-medium text-gray-300 hover:text-white">Projects</a>
        <a href="#why-me" class="text-2xl font-heading font-medium text-gray-300 hover:text-white">Why Work With Me</a>
        <a href="#contact" class="px-8 py-3.5 rounded-2xl bg-gradient-to-r from-indigo-500 to-purple-600 text-white font-medium text-lg">Get In Touch</a>
    </div>

    <!-- Hero Section -->
    <section class="relative pt-32 pb-20 md:pt-44 md:pb-28 max-w-7xl mx-auto px-6 min-h-[90vh] flex flex-col justify-center">
        <div class="grid grid-cols-1 lg:grid-cols-12 gap-12 items-center">
            <div class="lg:col-span-7 text-center lg:text-left space-y-6">
                <div class="inline-flex items-center gap-2 px-4 py-2 rounded-full glass-card text-xs font-semibold tracking-wide text-indigo-300 border border-indigo-500/25">
                    <span class="w-2.5 h-2.5 rounded-full bg-emerald-400 animate-pulse"></span> Available for Freelance Work
                </div>
                <h1 class="font-heading text-4xl sm:text-5xl lg:text-6xl font-extrabold tracking-tight text-white leading-[1.12]">
                    Hi, I'm <span class="text-gradient-primary">Demmy</span> <br>
                    <span class="text-gray-200">Python & Flask Developer</span>
                </h1>
                <p class="text-lg text-gray-400 max-w-2xl mx-auto lg:mx-0 leading-relaxed">
                    I build premium web applications, business tools, management systems, and automation solutions using Python and Flask.
                </p>
                <div class="flex flex-col sm:flex-row items-center justify-center lg:justify-start gap-4 pt-4">
                    <a href="#contact" class="w-full sm:w-auto px-8 py-4 bg-gradient-to-r from-indigo-500 to-purple-600 hover:from-indigo-600 hover:to-purple-700 text-white font-medium rounded-2xl shadow-lg shadow-indigo-500/25 transition-all transform hover:-translate-y-1 text-center flex items-center justify-center gap-2 group">
                        Hire Me <i data-lucide="arrow-right" class="w-4 h-4 group-hover:translate-x-1 transition-transform"></i>
                    </a>
                    <a href="#projects" class="w-full sm:w-auto px-8 py-4 glass-card hover:bg-white/5 text-gray-200 hover:text-white font-medium rounded-2xl transition-all border border-white/10 text-center">
                        View My Projects
                    </a>
                </div>
            </div>
            
            <!-- Interactive Live Python terminal sandbox -->
            <div class="lg:col-span-5 relative flex flex-col justify-center lg:justify-end animate-float">
                <div class="absolute -inset-1 bg-gradient-to-r from-indigo-500 to-purple-500 rounded-2xl blur-xl opacity-20"></div>
                <div class="w-full max-w-[460px] glass-card rounded-2xl overflow-hidden shadow-2xl border border-white/10 flex flex-col">
                    <div class="bg-[#0b0f19]/80 px-5 py-3.5 flex items-center justify-between border-b border-white/5">
                        <div class="flex items-center gap-2">
                            <span class="w-3 h-3 rounded-full bg-red-500/80 inline-block"></span>
                            <span class="w-3 h-3 rounded-full bg-yellow-500/80 inline-block"></span>
                            <span class="w-3 h-3 rounded-full bg-green-500/80 inline-block"></span>
                            <span class="text-xs text-gray-500 font-mono ml-2">sandbox_env.py</span>
                        </div>
                        <span class="text-[10px] text-emerald-400 font-semibold uppercase tracking-wider bg-emerald-500/10 px-2.5 py-0.5 rounded-full">Interactive</span>
                    </div>
                    <div class="p-6 bg-[#090d16]/95 min-h-[260px] flex flex-col justify-between font-mono text-xs sm:text-[13px]">
                        <div class="space-y-3" id="sandbox-code">
                            <p class="text-purple-400"><span class="text-pink-500">from</span> app <span class="text-pink-500">import</span> demmy_services</p>
                            <p class="text-gray-400 mt-2"># Select an action to view mock Flask logs:</p>
                        </div>
                        <div class="mt-4 p-4 rounded-xl bg-[#03060c] border border-white/5 min-h-[120px] text-gray-300 relative">
                            <div class="absolute top-2 right-2 flex items-center gap-1.5">
                                <span class="w-1.5 h-1.5 rounded-full bg-indigo-500 animate-ping"></span>
                                <span class="text-[9px] text-indigo-400 font-bold uppercase">Terminal</span>
                            </div>
                            <pre class="whitespace-pre-wrap leading-relaxed text-indigo-200" id="terminal-screen">>>> Select an action below to execute real-time backend logic simulations...</pre>
                        </div>
                        <div class="grid grid-cols-3 gap-2 mt-5">
                            <button onclick="runSandbox('students')" class="py-2.5 px-2 rounded-lg bg-indigo-500/10 hover:bg-indigo-500/20 text-indigo-300 border border-indigo-500/20 transition-all font-semibold hover:scale-[1.02] text-center text-xs">Students</button>
                            <button onclick="runSandbox('expenses')" class="py-2.5 px-2 rounded-lg bg-purple-500/10 hover:bg-purple-500/20 text-purple-300 border border-purple-500/20 transition-all font-semibold hover:scale-[1.02] text-center text-xs">Expenses</button>
                            <button onclick="runSandbox('invoice')" class="py-2.5 px-2 rounded-lg bg-pink-500/10 hover:bg-pink-500/20 text-pink-300 border border-pink-500/20 transition-all font-semibold hover:scale-[1.02] text-center text-xs">Invoices</button>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- About Me Section -->
    <section id="about" class="py-20 max-w-7xl mx-auto px-6 border-t border-white/[0.03] reveal">
        <div class="max-w-3xl mx-auto text-center space-y-4">
            <h2 class="font-heading text-3xl font-bold text-white tracking-tight">About Me</h2>
            <div class="w-12 h-1 bg-gradient-to-r from-indigo-500 to-purple-500 mx-auto rounded-full"></div>
            <p class="text-lg text-gray-300 leading-relaxed pt-4">
                I am a specialized Python developer focused completely on building practical, high-performance software solutions for businesses and individuals. I highly enjoy engineering systems that abstract complexity away, solve messy real-world problems, and tangibly optimize modern productivity workflows.
            </p>
        </div>
    </section>

    <!-- Services Section -->
    <section id="services" class="py-24 max-w-7xl mx-auto px-6 border-t border-white/[0.03] reveal">
        <div class="text-center space-y-3 mb-16">
            <h2 class="font-heading text-3xl font-bold text-white tracking-tight">Services</h2>
            <p class="text-gray-400 text-sm max-w-md mx-auto">Production-grade applications built with precision, speed, and premium styling.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            <div class="glass-card p-8 rounded-2xl border border-white/5 hover:border-indigo-500/30 transition-all duration-300 group">
                <div class="w-12 h-12 rounded-xl bg-indigo-500/10 flex items-center justify-center text-indigo-400 group-hover:bg-indigo-500 group-hover:text-white transition-all mb-6">
                    <i data-lucide="boxes" class="w-6 h-6"></i>
                </div>
                <h3 class="font-heading font-bold text-white text-xl mb-2">Inventory Management Systems</h3>
                <p class="text-sm text-gray-400 leading-relaxed">Integrated multi-item database logic, real-time stock counts, status indicators, and tracking models.</p>
            </div>
            <div class="glass-card p-8 rounded-2xl border border-white/5 hover:border-purple-500/30 transition-all duration-300 group">
                <div class="w-12 h-12 rounded-xl bg-purple-500/10 flex items-center justify-center text-purple-400 group-hover:bg-purple-500 group-hover:text-white transition-all mb-6">
                    <i data-lucide="users" class="w-6 h-6"></i>
                </div>
                <h3 class="font-heading font-bold text-white text-xl mb-2">Customer Management Systems</h3>
                <p class="text-sm text-gray-400 leading-relaxed">Fast customer registry search dashboards, metadata structures, and operational logging layouts.</p>
            </div>
            <div class="glass-card p-8 rounded-2xl border border-white/5 hover:border-pink-500/30 transition-all duration-300 group">
                <div class="w-12 h-12 rounded-xl bg-pink-500/10 flex items-center justify-center text-pink-400 group-hover:bg-pink-500 group-hover:text-white transition-all mb-6">
                    <i data-lucide="wallet" class="w-6 h-6"></i>
                </div>
                <h3 class="font-heading font-bold text-white text-xl mb-2">Expense Tracking Applications</h3>
                <p class="text-sm text-gray-400 leading-relaxed">Clean financial logging calculators, visual balance indicators, and spending summaries.</p>
            </div>
            <div class="glass-card p-8 rounded-2xl border border-white/5 hover:border-blue-500/30 transition-all duration-300 group">
                <div class="w-12 h-12 rounded-xl bg-blue-500/10 flex items-center justify-center text-blue-400 group-hover:bg-blue-500 group-hover:text-white transition-all mb-6">
                    <i data-lucide="file-text" class="w-6 h-6"></i>
                </div>
                <h3 class="font-heading font-bold text-white text-xl mb-2">Invoice Generators</h3>
                <p class="text-sm text-gray-400 leading-relaxed">Invoicing frameworks featuring automated multiplication tables, custom lines addition, and print pages.</p>
            </div>
            <div class="glass-card p-8 rounded-2xl border border-white/5 hover:border-yellow-500/30 transition-all duration-300 group">
                <div class="w-12 h-12 rounded-xl bg-yellow-500/10 flex items-center justify-center text-yellow-400 group-hover:bg-yellow-500 group-hover:text-white transition-all mb-6">
                    <i data-lucide="layout" class="w-6 h-6"></i>
                </div>
                <h3 class="font-heading font-bold text-white text-xl mb-2">Portfolio Websites</h3>
                <p class="text-sm text-gray-400 leading-relaxed">Stunning modern web interfaces that perfectly represent SaaS projects with premium high-end gradients.</p>
            </div>
            <div class="glass-card p-8 rounded-2xl border border-white/5 hover:border-emerald-500/30 transition-all duration-300 group">
                <div class="w-12 h-12 rounded-xl bg-emerald-500/10 flex items-center justify-center text-emerald-400 group-hover:bg-emerald-500 group-hover:text-white transition-all mb-6">
                    <i data-lucide="cpu" class="w-6 h-6"></i>
                </div>
                <h3 class="font-heading font-bold text-white text-xl mb-2">Custom Flask Web Applications</h3>
                <p class="text-sm text-gray-400 leading-relaxed">Bespoke full-stack microservices linking secure Python backends with sleek interactive frontends.</p>
            </div>
        </div>
    </section>

    <!-- Skills Section -->
    <section id="skills" class="py-20 max-w-7xl mx-auto px-6 border-t border-white/[0.03] reveal">
        <div class="text-center space-y-3 mb-12">
            <h2 class="font-heading text-3xl font-bold text-white tracking-tight">Skills</h2>
            <p class="text-gray-400 text-sm max-w-md mx-auto">The tech stack I use to power modern interactive applications.</p>
        </div>
        <div class="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-5 gap-4">
            <div class="glass-card p-4 rounded-xl text-center border border-white/5 hover:border-indigo-500/30 transition-all"><p class="font-heading font-bold text-white text-sm">Python</p></div>
            <div class="glass-card p-4 rounded-xl text-center border border-white/5 hover:border-indigo-500/30 transition-all"><p class="font-heading font-bold text-white text-sm">Flask</p></div>
            <div class="glass-card p-4 rounded-xl text-center border border-white/5 hover:border-indigo-500/30 transition-all"><p class="font-heading font-bold text-white text-sm">HTML</p></div>
            <div class="glass-card p-4 rounded-xl text-center border border-white/5 hover:border-indigo-500/30 transition-all"><p class="font-heading font-bold text-white text-sm">CSS</p></div>
            <div class="glass-card p-4 rounded-xl text-center border border-white/5 hover:border-indigo-500/30 transition-all"><p class="font-heading font-bold text-white text-sm">File Handling</p></div>
            <div class="glass-card p-4 rounded-xl text-center border border-white/5 hover:border-indigo-500/30 transition-all"><p class="font-heading font-bold text-white text-sm">SQLite</p></div>
            <div class="glass-card p-4 rounded-xl text-center border border-white/5 hover:border-indigo-500/30 transition-all"><p class="font-heading font-bold text-white text-sm">Web Dev</p></div>
            <div class="glass-card p-4 rounded-xl text-center border border-white/5 hover:border-indigo-500/30 transition-all"><p class="font-heading font-bold text-white text-sm">Problem Solving</p></div>
            <div class="glass-card p-4 rounded-xl text-center border border-white/5 hover:border-indigo-500/30 transition-all"><p class="font-heading font-bold text-white text-sm">Automation</p></div>
        </div>
    </section>

    <!-- Projects Section Gallery with ACTIVE Frontends -->
    <section id="projects" class="py-24 max-w-7xl mx-auto px-6 border-t border-white/[0.03] reveal">
        <div class="text-center space-y-3 mb-16">
            <h2 class="font-heading text-3xl font-bold text-white tracking-tight">Interactive Project Gallery</h2>
            <p class="text-gray-400 text-sm max-w-md mx-auto">These are not just images. Click **"Interact Live"** below on any card to run the actual frontend app right in your browser!</p>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-3 gap-8">
            
            <!-- Project 1: Student Management System -->
            <div class="glass-card rounded-2xl overflow-hidden flex flex-col border border-white/5 hover:border-indigo-500/20 group transition-all duration-300">
                <!-- App Window Header -->
                <div class="bg-[#0b0f19] px-4 py-3 border-b border-white/5 flex items-center justify-between">
                    <div class="flex items-center gap-1.5">
                        <span class="w-2.5 h-2.5 rounded-full bg-red-500/60 inline-block"></span>
                        <span class="text-[11px] text-gray-400 font-mono">student_dashboard.html</span>
                    </div>
                    <span class="text-[9px] font-mono tracking-wider text-indigo-400 bg-indigo-500/10 px-2.5 py-0.5 rounded-full font-bold">Front-End Live</span>
                </div>

                <!-- Interactive App Screen -->
                <div class="h-64 bg-[#050811] p-4 flex flex-col justify-between overflow-y-auto preview-scroll text-xs border-b border-white/5 relative">
                    <!-- Screen Overlay (Option A: Screenshot with glass overlay) -->
                    <div id="p1-overlay" class="absolute inset-0 transition-all duration-300 bg-gradient-to-br from-[#121829] to-[#050811]">
                        <!-- Screenshot Cover Image -->
                        <img src="images/student-sys.png" alt="Student Management System" class="w-full h-full object-cover" onerror="this.classList.add('hidden')">
                        <!-- Dark Glass Hover Plate -->
                        <div class="absolute inset-0 bg-[#070a13]/80 backdrop-blur-[2px] flex flex-col items-center justify-center p-6 text-center space-y-3">
                            <i data-lucide="graduation-cap" class="w-10 h-10 text-indigo-400"></i>
                            <div>
                                <p class="font-heading font-bold text-white">Student Management</p>
                                <p class="text-[10px] text-gray-500 mt-0.5">Manage records dynamically in browser memory.</p>
                            </div>
                            <button onclick="startApp(1)" class="px-4 py-2 rounded-xl bg-indigo-500 text-white text-xs font-bold hover:bg-indigo-600 transition-colors shadow-lg flex items-center gap-1.5">
                                <i data-lucide="play" class="w-3.5 h-3.5"></i> Interact Live Demo
                            </button>
                        </div>
                    </div>

                    <!-- Actual Active Frontend -->
                    <div class="space-y-4">
                        <div class="flex gap-2">
                            <input type="text" id="p1-input-name" placeholder="Student Name" class="flex-1 bg-[#111726] border border-white/10 rounded px-2.5 py-1.5 text-white focus:outline-none text-[11px]">
                            <button onclick="addStudent()" class="px-3 py-1.5 bg-indigo-500 text-white rounded font-bold hover:bg-indigo-600 text-[11px]">Add</button>
                        </div>
                        <div class="space-y-1.5">
                            <div class="flex items-center justify-between border-b border-white/5 pb-1"><span class="text-[10px] text-gray-500 uppercase tracking-wider font-semibold">Active Directory</span><span id="p1-count" class="text-[10px] text-indigo-400 font-bold">3 records</span></div>
                            <div id="p1-list" class="space-y-1.5 max-h-32 overflow-y-auto">
                                <!-- Appended dynamically -->
                            </div>
                        </div>
                    </div>
                </div>
                
                <div class="p-6 flex-1 flex flex-col justify-between">
                    <div class="space-y-3">
                        <h3 class="font-heading text-xl font-bold text-white group-hover:text-indigo-400 transition-all">Student Management System</h3>
                        <p class="text-gray-400 text-sm leading-relaxed">A specialized dashboard managing student directories, search registries, creation workflows, and secure state deletion records.</p>
                        <div class="pt-2 flex gap-1.5 flex-wrap"><span class="text-[10px] font-mono tracking-wider text-indigo-300 bg-indigo-500/10 px-2 py-0.5 rounded-md font-semibold">Python</span><span class="text-[10px] font-mono tracking-wider text-purple-300 bg-purple-500/10 px-2 py-0.5 rounded-md font-semibold">Flask</span><span class="text-[10px] font-mono tracking-wider text-emerald-300 bg-emerald-500/10 px-2 py-0.5 rounded-md font-semibold">SQLite</span></div>
                    </div>
                    <div class="grid grid-cols-2 gap-3 pt-6 border-t border-white/5 mt-6">
                        <button onclick="startApp(1)" class="px-4 py-2.5 rounded-xl bg-white/5 hover:bg-white/10 text-white font-semibold text-xs transition-colors flex items-center justify-center gap-2 border border-white/10"><i data-lucide="play" class="w-3.5 h-3.5"></i> Live Demo</button>
                        <a href="https://github.com" target="_blank" class="px-4 py-2.5 rounded-xl bg-indigo-500/10 hover:bg-indigo-500/20 text-indigo-300 font-semibold text-xs transition-colors flex items-center justify-center gap-2 border border-indigo-500/20"><i data-lucide="github" class="w-3.5 h-3.5"></i> GitHub</a>
                    </div>
                </div>
            </div>

            <!-- Project 2: Expense Tracker -->
            <div class="glass-card rounded-2xl overflow-hidden flex flex-col border border-white/5 hover:border-purple-500/20 group transition-all duration-300">
                <!-- App Window Header -->
                <div class="bg-[#0b0f19] px-4 py-3 border-b border-white/5 flex items-center justify-between">
                    <div class="flex items-center gap-1.5">
                        <span class="w-2.5 h-2.5 rounded-full bg-yellow-500/60 inline-block"></span>
                        <span class="text-[11px] text-gray-400 font-mono">expense_tracker.html</span>
                    </div>
                    <span class="text-[9px] font-mono tracking-wider text-purple-400 bg-purple-500/10 px-2.5 py-0.5 rounded-full font-bold">Front-End Live</span>
                </div>

                <!-- Interactive App Screen -->
                <div class="h-64 bg-[#050811] p-4 flex flex-col justify-between overflow-y-auto preview-scroll text-xs border-b border-white/5 relative">
                    <!-- Screen Overlay (Option A: Screenshot with glass overlay) -->
                    <div id="p2-overlay" class="absolute inset-0 transition-all duration-300 bg-gradient-to-br from-[#121829] to-[#050811]">
                        <!-- Screenshot Cover Image -->
                        <img src="images/expense-tracker.png" alt="Expense Tracker" class="w-full h-full object-cover" onerror="this.classList.add('hidden')">
                        <!-- Dark Glass Hover Plate -->
                        <div class="absolute inset-0 bg-[#070a13]/80 backdrop-blur-[2px] flex flex-col items-center justify-center p-6 text-center space-y-3">
                            <i data-lucide="wallet" class="w-10 h-10 text-purple-400"></i>
                            <div>
                                <p class="font-heading font-bold text-white">Expense Tracker</p>
                                <p class="text-[10px] text-gray-500 mt-0.5">Add transactions and monitor mathematical balances live.</p>
                            </div>
                            <button onclick="startApp(2)" class="px-4 py-2 rounded-xl bg-purple-500 text-white text-xs font-bold hover:bg-purple-600 transition-colors shadow-lg flex items-center gap-1.5">
                                <i data-lucide="play" class="w-3.5 h-3.5"></i> Interact Live Demo
                            </button>
                        </div>
                    </div>

                    <!-- Actual Active Frontend -->
                    <div class="space-y-4">
                        <div class="grid grid-cols-2 gap-2">
                            <input type="text" id="p2-input-title" placeholder="e.g. Server Hosting" class="bg-[#111726] border border-white/10 rounded px-2.5 py-1 text-[11px] text-white">
                            <input type="number" id="p2-input-amt" placeholder="Amount ($)" class="bg-[#111726] border border-white/10 rounded px-2.5 py-1 text-[11px] text-white">
                        </div>
                        <button onclick="addExpense()" class="w-full py-1.5 bg-purple-500 text-white rounded font-bold hover:bg-purple-600 text-[11px]">Add Entry</button>
                        <div class="border-t border-white/5 pt-3">
                            <div class="flex items-center justify-between text-gray-400"><p>Total Outflows:</p><span id="p2-total" class="text-purple-400 font-bold">$0.00</span></div>
                            <div id="p2-list" class="space-y-1 mt-2 max-h-20 overflow-y-auto">
                                <!-- Appended dynamically -->
                            </div>
                        </div>
                    </div>
                </div>
                
                <div class="p-6 flex-1 flex flex-col justify-between">
                    <div class="space-y-3">
                        <h3 class="font-heading text-xl font-bold text-white group-hover:text-purple-400 transition-all">Expense Tracker</h3>
                        <p class="text-gray-400 text-sm leading-relaxed">A specialized cash management application tracking active transaction streams, outlays, math limits, and dynamic reporting lists.</p>
                        <div class="pt-2 flex gap-1.5 flex-wrap"><span class="text-[10px] font-mono tracking-wider text-indigo-300 bg-indigo-500/10 px-2 py-0.5 rounded-md font-semibold">Python</span><span class="text-[10px] font-mono tracking-wider text-purple-300 bg-purple-500/10 px-2 py-0.5 rounded-md font-semibold">Flask</span><span class="text-[10px] font-mono tracking-wider text-emerald-300 bg-emerald-500/10 px-2 py-0.5 rounded-md font-semibold">HTML/CSS</span></div>
                    </div>
                    <div class="grid grid-cols-2 gap-3 pt-6 border-t border-white/5 mt-6">
                        <button onclick="startApp(2)" class="px-4 py-2.5 rounded-xl bg-white/5 hover:bg-white/10 text-white font-semibold text-xs transition-colors flex items-center justify-center gap-2 border border-white/10"><i data-lucide="play" class="w-3.5 h-3.5"></i> Live Demo</button>
                        <a href="https://github.com" target="_blank" class="px-4 py-2.5 rounded-xl bg-purple-500/10 hover:bg-purple-500/20 text-purple-300 font-semibold text-xs transition-colors flex items-center justify-center gap-2 border border-purple-500/20"><i data-lucide="github" class="w-3.5 h-3.5"></i> GitHub</a>
                    </div>
                </div>
            </div>

            <!-- Project 3: Invoice Generator -->
            <div class="glass-card rounded-2xl overflow-hidden flex flex-col border border-white/5 hover:border-pink-500/20 group transition-all duration-300">
                <!-- App Window Header -->
                <div class="bg-[#0b0f19] px-4 py-3 border-b border-white/5 flex items-center justify-between">
                    <div class="flex items-center gap-1.5">
                        <span class="w-2.5 h-2.5 rounded-full bg-green-500/60 inline-block"></span>
                        <span class="text-[11px] text-gray-400 font-mono">invoice_generator.html</span>
                    </div>
                    <span class="text-[9px] font-mono tracking-wider text-pink-400 bg-pink-500/10 px-2.5 py-0.5 rounded-full font-bold">Front-End Live</span>
                </div>

                <!-- Interactive App Screen -->
                <div class="h-64 bg-[#050811] p-4 flex flex-col justify-between overflow-y-auto preview-scroll text-xs border-b border-white/5 relative">
                    <!-- Screen Overlay (Option A: Screenshot with glass overlay) -->
                    <div id="p3-overlay" class="absolute inset-0 transition-all duration-300 bg-gradient-to-br from-[#121829] to-[#050811]">
                        <!-- Screenshot Cover Image -->
                        <img src="images/invoice-gen.png" alt="Invoice Generator" class="w-full h-full object-cover" onerror="this.classList.add('hidden')">
                        <!-- Dark Glass Hover Plate -->
                        <div class="absolute inset-0 bg-[#070a13]/80 backdrop-blur-[2px] flex flex-col items-center justify-center p-6 text-center space-y-3">
                            <i data-lucide="file-text" class="w-10 h-10 text-pink-400"></i>
                            <div>
                                <p class="font-heading font-bold text-white">Invoice Generator</p>
                                <p class="text-[10px] text-gray-500 mt-0.5">Build a customized sales receipt with auto-math equations.</p>
                            </div>
                            <button onclick="startApp(3)" class="px-4 py-2 rounded-xl bg-pink-500 text-white text-xs font-bold hover:bg-pink-600 transition-colors shadow-lg flex items-center gap-1.5">
                                <i data-lucide="play" class="w-3.5 h-3.5"></i> Interact Live Demo
                            </button>
                        </div>
                    </div>

                    <!-- Actual Active Frontend -->
                    <div class="space-y-4">
                        <div class="grid grid-cols-3 gap-1.5">
                            <input type="text" id="p3-input-item" placeholder="Product" class="bg-[#111726] border border-white/10 rounded px-2 py-1 text-[10px] text-white">
                            <input type="number" id="p3-input-price" placeholder="Price" class="bg-[#111726] border border-white/10 rounded px-2 py-1 text-[10px] text-white">
                            <input type="number" id="p3-input-qty" placeholder="Qty" class="bg-[#111726] border border-white/10 rounded px-2 py-1 text-[10px] text-white">
                        </div>
                        <button onclick="addInvoiceItem()" class="w-full py-1.5 bg-pink-500 text-white rounded font-bold hover:bg-pink-600 text-[11px]">Append Line Item</button>
                        <div class="border-t border-white/5 pt-2 space-y-1">
                            <div class="flex items-center justify-between text-gray-400 text-[10px]"><p>Invoice ID:</p><span class="text-white font-mono">#INV-2026-001</span></div>
                            <div class="flex items-center justify-between text-gray-300"><p class="font-bold">Total Bill (with tax):</p><span id="p3-total" class="text-pink-400 font-bold">$0.00</span></div>
                        </div>
                    </div>
                </div>
                
                <div class="p-6 flex-1 flex flex-col justify-between">
                    <div class="space-y-3">
                        <h3 class="font-heading text-xl font-bold text-white group-hover:text-pink-400 transition-all">Invoice Generator</h3>
                        <p class="text-gray-400 text-sm leading-relaxed">A professional invoice generating system that tracks multiple product pricing values, calculations, and generates invoices instantly.</p>
                        <div class="pt-2 flex gap-1.5 flex-wrap"><span class="text-[10px] font-mono tracking-wider text-indigo-300 bg-indigo-500/10 px-2 py-0.5 rounded-md font-semibold">Python</span><span class="text-[10px] font-mono tracking-wider text-purple-300 bg-purple-500/10 px-2 py-0.5 rounded-md font-semibold">Flask</span><span class="text-[10px] font-mono tracking-wider text-emerald-300 bg-emerald-500/10 px-2 py-0.5 rounded-md font-semibold">CSS Grid</span></div>
                    </div>
                    <div class="grid grid-cols-2 gap-3 pt-6 border-t border-white/5 mt-6">
                        <button onclick="startApp(3)" class="px-4 py-2.5 rounded-xl bg-white/5 hover:bg-white/10 text-white font-semibold text-xs transition-colors flex items-center justify-center gap-2 border border-white/10"><i data-lucide="play" class="w-3.5 h-3.5"></i> Live Demo</button>
                        <a href="https://github.com" target="_blank" class="px-4 py-2.5 rounded-xl bg-pink-500/10 hover:bg-pink-500/20 text-pink-300 font-semibold text-xs transition-colors flex items-center justify-center gap-2 border border-pink-500/20"><i data-lucide="github" class="w-3.5 h-3.5"></i> GitHub</a>
                    </div>
                </div>
            </div>

        </div>
    </section>

    <!-- Why Work With Me Section -->
    <section id="why-me" class="py-20 max-w-7xl mx-auto px-6 border-t border-white/[0.03] reveal">
        <div class="text-center space-y-3 mb-16">
            <h2 class="font-heading text-3xl font-bold text-white tracking-tight">Why Work With Me</h2>
            <p class="text-gray-400 text-sm max-w-md mx-auto">Providing high-value reliability that protects your product lifecycle.</p>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-6">
            <div class="glass-card p-6 rounded-2xl text-center flex flex-col items-center space-y-3"><div class="p-3 rounded-xl bg-indigo-500/10 text-indigo-400"><i data-lucide="shield-check" class="w-6 h-6"></i></div><h4 class="font-heading font-bold text-white text-sm">Quality Work</h4></div>
            <div class="glass-card p-6 rounded-2xl text-center flex flex-col items-center space-y-3"><div class="p-3 rounded-xl bg-purple-500/10 text-purple-400"><i data-lucide="rocket" class="w-6 h-6"></i></div><h4 class="font-heading font-bold text-white text-sm">Fast Learner</h4></div>
            <div class="glass-card p-6 rounded-2xl text-center flex flex-col items-center space-y-3"><div class="p-3 rounded-xl bg-emerald-500/10 text-emerald-400"><i data-lucide="message-square" class="w-6 h-6"></i></div><h4 class="font-heading font-bold text-white text-sm">Communication</h4></div>
            <div class="glass-card p-6 rounded-2xl text-center flex flex-col items-center space-y-3"><div class="p-3 rounded-xl bg-blue-500/10 text-blue-400"><i data-lucide="lightbulb" class="w-6 h-6"></i></div><h4 class="font-heading font-bold text-white text-sm">Problem Solver</h4></div>
            <div class="glass-card p-6 rounded-2xl text-center flex flex-col items-center space-y-3"><div class="p-3 rounded-xl bg-pink-500/10 text-pink-400"><i data-lucide="heart" class="w-6 h-6"></i></div><h4 class="font-heading font-bold text-white text-sm">Client Satisfaction</h4></div>
        </div>
    </section>

    <!-- Contact Section -->
    <section id="contact" class="py-20 max-w-7xl mx-auto px-6 border-t border-white/[0.03] mb-12 reveal">
        <div class="relative rounded-3xl glass-card overflow-hidden p-8 sm:p-12 md:p-16 border border-white/10 shadow-2xl">
            <div class="absolute inset-0 bg-gradient-to-r from-indigo-500/10 to-purple-500/10 pointer-events-none"></div>
            <div class="relative max-w-2xl mx-auto text-center space-y-8">
                <div class="space-y-3">
                    <h2 class="font-heading text-3xl sm:text-4xl font-bold text-white tracking-tight">Let's Work Together</h2>
                    <p class="text-gray-400 text-base max-w-md mx-auto">Have an application idea or automated workflows that need executing? Let's connect.</p>
                </div>
                <div class="inline-flex items-center gap-3 px-5 py-3 rounded-xl bg-[#0b0f19] border border-white/5 text-sm text-gray-300 font-mono">
                    <i data-lucide="mail" class="w-4 h-4 text-indigo-400"></i><span>demmy.webdev@gmail.com</span>
                </div>
                <div class="flex flex-col sm:flex-row items-center justify-center gap-4">
                    <a href="mailto:demmy.webdev@gmail.com" class="px-8 py-4 bg-gradient-to-r from-indigo-500 to-purple-600 text-white font-medium rounded-xl flex items-center justify-center gap-2 w-full sm:w-auto"><i data-lucide="mail" class="w-4 h-4"></i> Email Me</a>
                </div>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer class="bg-[#04060c] border-t border-white/[0.04] py-12">
        <div class="max-w-7xl mx-auto px-6 flex flex-col sm:flex-row items-center justify-between gap-6 text-center sm:text-left">
            <div>
                <p class="font-heading text-lg font-bold text-white">Demmy Portfolio</p>
                <p class="text-xs text-indigo-400 mt-0.5 font-medium tracking-wide">Python & Flask Developer</p>
            </div>
            <p class="text-xs text-gray-600 font-mono">&copy; 2026 Demmy. Engineered for scale.</p>
        </div>
    </footer>

    <!-- Interactive Scripts Area -->
    <script>
        lucide.createIcons();

        // Mobile Menu Toggle Logic
        const menuBtn = document.getElementById('menu-btn');
        const mobileMenu = document.getElementById('mobile-menu');
        const menuIcon = document.getElementById('menu-icon');
        let isMenuOpen = false;

        menuBtn.addEventListener('click', () => {
            isMenuOpen = !isMenuOpen;
            if (isMenuOpen) {
                mobileMenu.classList.remove('opacity-0', 'pointer-events-none');
                menuIcon.setAttribute('data-lucide', 'x');
            } else {
                mobileMenu.classList.add('opacity-0', 'pointer-events-none');
                menuIcon.setAttribute('data-lucide', 'menu');
            }
            lucide.createIcons();
        });

        // Live Code Sandbox Panel
        const terminalOutputMap = {
            students: `>>> Connected to SQLite successfully.\n>>> EXECUTING QUERY: SELECT * FROM students;\n>>> MATCH FOUND: Active Records Tracked Successfully.`,
            expenses: `>>> Parsing logic: SUM(monthly_outflow)...\n>>> Balance Calculated: Stable & Highly Optimized.`,
            invoice: `>>> Generating INV-2026-001...\n>>> Status: Multi-product array calculation mapped successfully [OK].`
        };

        const codeBlockMap = {
            students: `<p class="text-purple-400"><span class="text-pink-500">from</span> app <span class="text-pink-500">import</span> db</p><p class="text-gray-300">db.session.query(Students).all()</p>`,
            expenses: `<p class="text-purple-400"><span class="text-pink-500">return</span> sum(item.val <span class="text-pink-500">for</span> item <span class="text-pink-500">in</span> expenses)</p>`,
            invoice: `<p class="text-purple-400">invoice = Invoice(number=<span class="text-yellow-400">"INV-2026-01"</span>)</p>`
        };

        function runSandbox(action) {
            document.getElementById('sandbox-code').innerHTML = codeBlockMap[action];
            document.getElementById('terminal-screen').innerText = ">>> Executing python logic...";
            setTimeout(() => {
                document.getElementById('terminal-screen').innerText = terminalOutputMap[action];
            }, 300);
        }

        // Active Front-End Previews Logic
        function startApp(id) {
            document.getElementById(`p${id}-overlay`).classList.add('opacity-0', 'pointer-events-none');
        }

        // Project 1 Frontend: Student DB state
        let studentDB = [
            { id: 1, name: 'Alex Johnson' },
            { id: 2, name: 'Sophia Miller' },
            { id: 3, name: 'Marcus Davis' }
        ];

        function renderStudents() {
            const list = document.getElementById('p1-list');
            const count = document.getElementById('p1-count');
            list.innerHTML = '';
            count.innerText = `${studentDB.length} records`;

            studentDB.forEach((student, index) => {
                list.innerHTML += `
                    <div class="flex items-center justify-between bg-[#111726]/80 px-3 py-2 rounded border border-white/5">
                        <div class="flex items-center gap-2">
                            <span class="text-[10px] text-indigo-400 font-mono">#${index+1}</span>
                            <span class="text-white font-medium text-[11px]">${student.name}</span>
                        </div>
                        <button onclick="removeStudent(${student.id})" class="text-red-400 hover:text-red-300 text-[10px] font-bold">Delete</button>
                    </div>
                `;
            });
        }

        function addStudent() {
            const input = document.getElementById('p1-input-name');
            const name = input.value.trim();
            if (name) {
                studentDB.push({ id: Date.now(), name: name });
                input.value = '';
                renderStudents();
            }
        }

        function removeStudent(id) {
            studentDB = studentDB.filter(s => s.id !== id);
            renderStudents();
        }

        // Project 2 Frontend: Expense Tracker state
        let expensesList = [
            { name: 'Server DB Hosting', amount: 120 },
            { name: 'API Services', amount: 85 }
        ];

        function renderExpenses() {
            const list = document.getElementById('p2-list');
            const totalElement = document.getElementById('p2-total');
            list.innerHTML = '';
            
            let total = 0;
            expensesList.forEach(item => {
                total += item.amount;
                list.innerHTML += `
                    <div class="flex items-center justify-between bg-[#111726]/60 px-2 py-1 rounded text-[10px]">
                        <span class="text-gray-300">${item.name}</span>
                        <span class="text-purple-400 font-mono font-bold">-$${item.amount.toFixed(2)}</span>
                    </div>
                `;
            });
            totalElement.innerText = `$${total.toFixed(2)}`;
        }

        function addExpense() {
            const nameInput = document.getElementById('p2-input-title');
            const amtInput = document.getElementById('p2-input-amt');
            const name = nameInput.value.trim();
            const amt = parseFloat(amtInput.value);

            if (name && !isNaN(amt) && amt > 0) {
                expensesList.push({ name: name, amount: amt });
                nameInput.value = '';
                amtInput.value = '';
                renderExpenses();
            }
        }

        // Project 3 Frontend: Invoice state
        let invoiceLines = [
            { name: 'Web Engineering', price: 450, qty: 1 }
        ];

        function renderInvoice() {
            const totalElement = document.getElementById('p3-total');
            let subtotal = 0;
            invoiceLines.forEach(item => {
                subtotal += (item.price * item.qty);
            });
            let grandTotal = subtotal * 1.05; // 5% tax model
            totalElement.innerText = `$${grandTotal.toFixed(2)}`;
        }

        function addInvoiceItem() {
            const nameInput = document.getElementById('p3-input-item');
            const priceInput = document.getElementById('p3-input-price');
            const qtyInput = document.getElementById('p3-input-qty');
            
            const name = nameInput.value.trim();
            const price = parseFloat(priceInput.value);
            const qty = parseInt(qtyInput.value);

            if (name && !isNaN(price) && !isNaN(qty)) {
                invoiceLines.push({ name: name, price: price, qty: qty });
                nameInput.value = '';
                priceInput.value = '';
                qtyInput.value = '';
                renderInvoice();
            }
        }

        // Initial rendering for memories state
        renderStudents();
        renderExpenses();
        renderInvoice();

        // Scroll Reveal activation
        const revealObserver = new IntersectionObserver((entries, observer) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('active');
                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.1 });

        document.querySelectorAll('.reveal').forEach(el => revealObserver.observe(el));
    </script>
</body>
</html>

```
