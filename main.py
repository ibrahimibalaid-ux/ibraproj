import tkinter as tk 
from tkinter import ttk, messagebox, filedialog 
from dataclasses import dataclass 
from datetime import datetime 
from reportlab.lib.pagesizes import A4 
from reportlab.pdfgen import canvas 
from reportlab.lib.units import cm 
import locale

# ----------------------------- 
# Theme & Constants (Chic/Professional)
# ----------------------------- 
COLORS = {
    "bg_dark": "#1E1E2E",      # Deep Navy/Grey Background
    "bg_medium": "#252535",    # Slightly lighter for panels
    "fg_light": "#CDD6F4",     # Soft White Text
    "accent_cyan": "#89DCEB",  # Cyan (Tech)
    "accent_gold": "#F9E2AF",  # Gold (Elegant)
    "accent_pink": "#F5C2E7",  # Pink/Magenta (Modern)
    "accent_red": "#F38BA8",   # Red (Danger)
    "accent_green": "#A6E3A1", # Green (Success)
    "header_bg": "#11111B",    # Dark Header
    "selection": "#45475A",    # Selection Color
}

FONTS = {
    "header": ("Segoe UI", 18, "bold"),
    "subheader": ("Segoe UI", 12, "bold"),
    "normal": ("Segoe UI", 10),
    "code": ("Consolas", 10),
    "tab": ("Segoe UI", 10, "bold")
}

# ----------------------------- 
# Translations
# ----------------------------- 
TRANSLATIONS = {
    "FR": {
        "title": "Suite de Sécurité Unifiée – Audit & Scanners",
        "tab_network": " Audit Réseau ",
        "tab_scanners": " Scanners (SAST/DAST/IAST) ",
        "audit_title": "Audit de Configuration Réseau",
        "lab_label": "Lab:",
        "author_label": "Auteur:",
        "mode_label": "Mode:",
        "btn_audit": "Lancer Audit",
        "btn_fix": "Corriger",
        "btn_pdf": "PDF",
        "devices_header": "Équipements",
        "config_header": "Config",
        "vuln_header": "Vulnérabilités",
        "metrics_header": "Métriques",
        "logs_header": "Logs",
        "file_label": "Fichier / Dossier :",
        "url_label": "URL / Cible :",
        "btn_scan": "Lancer analyse",
        "results_header": "Résultats (Vulnérabilités)",
        "indicators_header": "Indicateurs (Réduction)",
        "col_severity": "Sévérité",
        "col_category": "Catégorie",
        "col_title": "Titre",
        "col_before": "Av.",
        "col_after": "Ap.",
        "col_red": "Red %",
        "pdf_report_title": "Rapport – Audit & Correction de Vulnérabilités",
        "pdf_context": "Contexte:",
        "pdf_author": "Auteur:",
        "pdf_mode": "Mode:",
        "pdf_date": "Date:",
        "pdf_metrics": "1) Indicateurs Avant / Après",
        "pdf_findings_before": "2) Vulnérabilités détectées (Avant)",
        "pdf_findings_after": "3) État Après correction (ou plan de correction)",
        "pdf_golden_rules": "4) Règles d'Or de Sécurité",
        "pdf_logs": "5) Journalisation (Logs)",
        "msg_audit_first": "Lancer d'abord l'audit.",
        "msg_pdf_success": "Rapport PDF généré avec succès.",
        "scan_sast": "SAST (Code)",
        "scan_dast": "DAST (Web)",
        "scan_iast": "IAST (Runtime)",
        "lang_fr": "Français",
        "lang_en": "English",
        "lang_ar": "العربية"
    },
    "EN": {
        "title": "Unified Security Suite – Audit & Scanners",
        "tab_network": " Network Audit ",
        "tab_scanners": " Scanners (SAST/DAST/IAST) ",
        "audit_title": "Network Configuration Audit",
        "lab_label": "Lab:",
        "author_label": "Author:",
        "mode_label": "Mode:",
        "btn_audit": "Run Audit",
        "btn_fix": "Fix Issues",
        "btn_pdf": "PDF Export",
        "devices_header": "Devices",
        "config_header": "Config",
        "vuln_header": "Vulnerabilities",
        "metrics_header": "Metrics",
        "logs_header": "Logs",
        "file_label": "File / Folder :",
        "url_label": "URL / Target :",
        "btn_scan": "Run Analysis",
        "results_header": "Results (Vulnerabilities)",
        "indicators_header": "Indicators (Reduction)",
        "col_severity": "Severity",
        "col_category": "Category",
        "col_title": "Title",
        "col_before": "Bef.",
        "col_after": "Aft.",
        "col_red": "Red %",
        "pdf_report_title": "Report – Vulnerability Audit & Remediation",
        "pdf_context": "Context:",
        "pdf_author": "Author:",
        "pdf_mode": "Mode:",
        "pdf_date": "Date:",
        "pdf_metrics": "1) Metrics Before / After",
        "pdf_findings_before": "2) Detected Vulnerabilities (Before)",
        "pdf_findings_after": "3) State After Remediation",
        "pdf_golden_rules": "4) Golden Security Rules",
        "pdf_logs": "5) Logs",
        "msg_audit_first": "Run audit first.",
        "msg_pdf_success": "PDF Report generated successfully.",
        "scan_sast": "SAST (Code)",
        "scan_dast": "DAST (Web)",
        "scan_iast": "IAST (Runtime)",
        "lang_fr": "French",
        "lang_en": "English",
        "lang_ar": "Arabic"
    },
    "AR": {
        "title": "مجموعة الأمان الموحدة - تدقيق وماسحات ضوئية",
        "tab_network": " تدقيق الشبكة ",
        "tab_scanners": " الماسحات (SAST/DAST/IAST) ",
        "audit_title": "تدقيق تكوين الشبكة",
        "lab_label": "المختبر:",
        "author_label": "المؤلف:",
        "mode_label": "الوضع:",
        "btn_audit": "بدء التدقيق",
        "btn_fix": "إصلاح",
        "btn_pdf": "تصدير PDF",
        "devices_header": "الأجهزة",
        "config_header": "التكوين",
        "vuln_header": "الثغرات الأمنية",
        "metrics_header": "المقاييس",
        "logs_header": "السجلات",
        "file_label": "ملف / مجلد :",
        "url_label": "رابط / هدف :",
        "btn_scan": "بدء التحليل",
        "results_header": "النتائج (الثغرات)",
        "indicators_header": "المؤشرات (التقليل)",
        "col_severity": "الخطورة",
        "col_category": "الفئة",
        "col_title": "العنوان",
        "col_before": "قبل",
        "col_after": "بعد",
        "col_red": "خفض %",
        "pdf_report_title": "تقرير - تدقيق وإصلاح الثغرات",
        "pdf_context": "السياق:",
        "pdf_author": "المؤلف:",
        "pdf_mode": "الوضع:",
        "pdf_date": "التاريخ:",
        "pdf_metrics": "1) المؤشرات قبل / بعد",
        "pdf_findings_before": "2) الثغرات المكتشفة (قبل)",
        "pdf_findings_after": "3) الحالة بعد الإصلاح",
        "pdf_golden_rules": "4) القواعد الذهبية للأمان",
        "pdf_logs": "5) السجلات",
        "msg_audit_first": "قم بتشغيل التدقيق أولاً.",
        "msg_pdf_success": "تم إنشاء تقرير PDF بنجاح.",
        "scan_sast": "SAST (كود)",
        "scan_dast": "DAST (ويب)",
        "scan_iast": "IAST (وقت التشغيل)",
        "lang_fr": "فرنسي",
        "lang_en": "إنجليزي",
        "lang_ar": "العربية"
    }
}

# ----------------------------- 
# Data structures 
# ----------------------------- 
@dataclass 
class MetricRow: 
    category: str 
    before: int 
    after: int 

    @property 
    def reduction_pct(self) -> float: 
        if self.before <= 0: 
            return 0.0 
        return ((self.before - self.after) / self.before) * 100.0 


@dataclass 
class Finding: 
    device: str 
    category: str 
    severity: str 
    title: str 
    evidence: str 
    recommendation: str 
    status: str  # detected / planned / applied 


# ----------------------------- 
# Network Audit Logic (Existing)
# ----------------------------- 
NETWORK_CATEGORIES = [ 
    "Services non sécurisés", 
    "Mots de passe faibles", 
    "Ports ouverts inutiles", 
    "Configurations non conformes", 
] 

SEVERITIES = ["Faible", "Moyenne", "Élevée"] 

DEMO_LAB = { 
    "lab_name": "Siège Province d’Ifrane (Simulation)", 
    "author": "IBRAHIMI BALAID", 
    "devices": [ 
        { 
            "hostname": "R1-IFRANE", 
            "vendor": "Cisco IOS (simulé)", 
            "config": """! 
service tcp-small-servers 
service udp-small-servers 
ip http server 
line vty 0 4 
 transport input telnet ssh 
login local 
! 
username admin password 1234 
! 
""", 
        }, 
        { 
            "hostname": "SRV-WEB", 
            "vendor": "Linux (simulé)", 
            "config": """# services 
http_enabled=true 
ftp_enabled=true 
ssh_protocol=2 
root_login=yes 
password_policy=minlen=6 
""", 
        }, 
    ], 
} 

def audit_device_config(device_name: str, vendor: str, config_text: str) -> list[Finding]: 
    """Deterministic checks (safe, defensive).""" 
    findings: list[Finding] = [] 
    text = config_text.lower() 

    # Insecure services 
    if "telnet" in text: 
        findings.append(Finding( 
            device=device_name, 
            category="Services non sécurisés", 
            severity="Élevée", 
            title="Accès Telnet détecté", 
            evidence="Présence de 'telnet' dans la configuration", 
            recommendation="Désactiver Telnet et autoriser uniquement SSH (v2).", 
            status="detected" 
        )) 
    if "ip http server" in text or "http_enabled=true" in text: 
        findings.append(Finding( 
            device=device_name, 
            category="Services non sécurisés", 
            severity="Moyenne", 
            title="Service HTTP détecté (non chiffré)", 
            evidence="HTTP actif dans la configuration", 
            recommendation="Désactiver HTTP ou migrer vers HTTPS avec TLS.", 
            status="detected" 
        )) 
    if "ftp" in text or "ftp_enabled=true" in text: 
        findings.append(Finding( 
            device=device_name, 
            category="Services non sécurisés", 
            severity="Moyenne", 
            title="Service FTP détecté", 
            evidence="FTP actif / mentionné dans la configuration", 
            recommendation="Désactiver FTP et utiliser SFTP/FTPS selon le besoin.", 
            status="detected" 
        )) 

    # Weak passwords / policy 
    if "password 1234" in text or "minlen=6" in text: 
        findings.append(Finding( 
            device=device_name, 
            category="Mots de passe faibles", 
            severity="Élevée", 
            title="Politique de mot de passe faible / mot de passe trivial", 
            evidence="Mot de passe simple ou longueur minimale insuffisante", 
            recommendation="Imposer min 10-12 caractères + complexité + rotation.", 
            status="detected" 
        )) 

    # Configuration compliance 
    if "root_login=yes" in text or "login local" in text: 
        findings.append(Finding( 
            device=device_name, 
            category="Configurations non conformes", 
            severity="Moyenne", 
            title="Paramètres d’accès à durcir", 
            evidence="Accès privilégié potentiellement trop permissif", 
            recommendation="Désactiver root_login, activer timeouts, bannières, SSH durci.", 
            status="detected" 
        )) 

    # Ports open (simulated by hints) 
    if "tcp-small-servers" in text or "udp-small-servers" in text: 
        findings.append(Finding( 
            device=device_name, 
            category="Ports ouverts inutiles", 
            severity="Faible", 
            title="Services 'small-servers' activés", 
            evidence="service tcp/udp-small-servers détecté", 
            recommendation="Désactiver les services non nécessaires.", 
            status="detected" 
        )) 

    return findings 

def apply_safe_transformations(config_text: str) -> str: 
    """Very conservative string-based transforms (demo).""" 
    t = config_text 
    t = t.replace("transport input telnet ssh", "transport input ssh") 
    t = t.replace("ip http server", "! ip http server (désactivé)") 
    t = t.replace("ftp_enabled=true", "ftp_enabled=false") 
    t = t.replace("root_login=yes", "root_login=no") 
    t = t.replace("minlen=6", "minlen=12") 
    t = t.replace("password 1234", "password <CHANGÉ>") 
    t = t.replace("service tcp-small-servers", "! service tcp-small-servers (désactivé)") 
    t = t.replace("service udp-small-servers", "! service udp-small-servers (désactivé)") 
    return t 

# ----------------------------- 
# Scanners Logic (New)
# ----------------------------- 
SCANNER_CATEGORIES = [
    "Injection",
    "Configuration de Sécurité",
    "Cryptographie",
    "Exposition de Données"
]

SAST_SIMULATION = [
    Finding("main.py", "Injection", "Élevée", "Injection SQL possible", "cursor.execute(query + input)", "Utiliser des requêtes paramétrées.", "detected"),
    Finding("config.yaml", "Configuration de Sécurité", "Moyenne", "Secret codé en dur", "secret_key: '12345'", "Utiliser des variables d'environnement.", "detected"),
    Finding("utils.py", "Cryptographie", "Faible", "Algorithme de hachage faible", "md5(password)", "Utiliser SHA-256 ou bcrypt.", "detected"),
    Finding("supabase/schema.sql", "Configuration de Sécurité", "Élevée", "RLS désactivé", "alter table profiles enable row level security; manquant", "Activer RLS sur toutes les tables publiques.", "detected")
]

DAST_SIMULATION = [
    Finding("https://webapp.local/login", "Configuration de Sécurité", "Moyenne", "En-tête X-Frame-Options manquant", "Réponse HTTP sans header de sécurité", "Configurer le serveur web pour envoyer les en-têtes de sécurité.", "detected"),
    Finding("https://webapp.local/api", "Exposition de Données", "Élevée", "Données sensibles en clair", "Réponse JSON contient des PII", "Chiffrer ou masquer les données sensibles.", "detected"),
    Finding("https://webapp.local/search", "Injection", "Élevée", "Cross-Site Scripting (XSS)", "Reflected XSS dans le paramètre q", "Échapper les entrées utilisateur et utiliser CSP.", "detected")
]

IAST_SIMULATION = [
    Finding("AuthModule", "Injection", "Élevée", "Injection SQL Runtime", "Détecté lors de l'exécution de login()", "Valider et assainir les entrées au runtime.", "detected"),
    Finding("SessionManager", "Configuration de Sécurité", "Moyenne", "Cookie sans Secure flag", "Set-Cookie envoyé sur HTTP", "Forcer HTTPS et Secure flag.", "detected"),
    Finding("DataProcessor", "Cryptographie", "Faible", "Génération de nombres aléatoires faible", "Utilisation de random() au lieu de secrets()", "Utiliser un CSPRNG.", "detected")
]

def run_scanner_simulation(scanner_type: str, target: str) -> list[Finding]:
    """Simulates a scan based on type."""
    # In a real app, this would use the target input
    if scanner_type == "SAST":
        # Simulate different findings for different files if needed, here generic
        return [Finding(**{**f.__dict__, "device": target if target else f.device}) for f in SAST_SIMULATION]
    elif scanner_type == "DAST":
        return [Finding(**{**f.__dict__, "device": target if target else f.device}) for f in DAST_SIMULATION]
    elif scanner_type == "IAST":
        return [Finding(**{**f.__dict__, "device": target if target else f.device}) for f in IAST_SIMULATION]
    return []

# ----------------------------- 
# Shared Utils
# ----------------------------- 
def summarize_metrics(findings_before: list[Finding], findings_after: list[Finding], categories: list[str]) -> list[MetricRow]: 
    def count_by_category(findings: list[Finding]) -> dict[str, int]: 
        counts = {c: 0 for c in categories} 
        for f in findings: 
            if f.category in counts: 
                counts[f.category] += 1 
            else:
                # Fallback for categories not in the main list
                if f.category not in counts:
                     counts[f.category] = 0
                counts[f.category] += 1
        return counts 

    b = count_by_category(findings_before) 
    a = count_by_category(findings_after) 
    
    # Merge all keys found
    all_cats = sorted(list(set(categories) | set(b.keys()) | set(a.keys())))
    
    rows = [] 
    for c in all_cats: 
        rows.append(MetricRow(c, b.get(c, 0), a.get(c, 0))) 
    return rows 

# ----------------------------- 
# PDF report 
# ----------------------------- 
def export_pdf(path: str, title_text: str, lab_name: str, author: str, mode: str, 
               findings_before: list[Finding], findings_after: list[Finding], 
               metrics: list[MetricRow], logs: list[str], lang_code: str = "FR") -> None: 
    c = canvas.Canvas(path, pagesize=A4) 
    width, height = A4 
    
    t = TRANSLATIONS[lang_code]

    def header(page_title: str): 
        c.setFont("Helvetica-Bold", 14) 
        c.drawString(2*cm, height - 2*cm, page_title) 
        c.setFont("Helvetica", 10) 
        c.drawString(2*cm, height - 2.7*cm, f"{t['pdf_context']} {lab_name}") 
        c.drawString(2*cm, height - 3.2*cm, f"{t['pdf_author']} {author}") 
        c.drawString(2*cm, height - 3.7*cm, f"{t['pdf_mode']} {mode}") 
        c.drawString(2*cm, height - 4.2*cm, f"{t['pdf_date']} {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}") 

    header(title_text) 

    y = height - 5.2*cm 

    # Metrics table 
    c.setFont("Helvetica-Bold", 12) 
    c.drawString(2*cm, y, t['pdf_metrics']) 
    y -= 0.7*cm 

    c.setFont("Helvetica-Bold", 10) 
    c.drawString(2*cm, y, t['col_category']) 
    c.drawString(10*cm, y, t['col_before']) 
    c.drawString(12*cm, y, t['col_after']) 
    c.drawString(14*cm, y, t['col_red']) 
    y -= 0.4*cm 
    c.setFont("Helvetica", 10) 

    for r in metrics: 
        invalid = r.after > r.before 
        c.drawString(2*cm, y, r.category) 
        c.drawString(10*cm, y, str(r.before)) 
        c.drawString(12*cm, y, str(r.after)) 
        c.drawString(14*cm, y, f"{r.reduction_pct:.1f}%{' (!)' if invalid else ''}") 
        y -= 0.45*cm 
        if y < 3*cm: 
            c.showPage() 
            header(t['title']) 
            y = height - 5.2*cm 

    # Findings 
    y -= 0.3*cm 
    c.setFont("Helvetica-Bold", 12) 
    c.drawString(2*cm, y, t['pdf_findings_before']) 
    y -= 0.7*cm 
    c.setFont("Helvetica", 10) 

    def write_findings(findings: list[Finding], y: float) -> float: 
        if not findings:
            c.drawString(2*cm, y, "---")
            y -= 0.42*cm
            return y

        for f in findings: 
            lines = [ 
                f"- [{f.severity}] {f.device} | {f.category} | {f.title}", 
                f"  Details: {f.evidence}", 
                f"  Reco: {f.recommendation}", 
            ] 
            for line in lines: 
                c.drawString(2*cm, y, line[:120]) 
                y -= 0.42*cm 
                if y < 3*cm: 
                    c.showPage() 
                    header(t['title']) 
                    y = height - 5.2*cm 
        return y 

    y = write_findings(findings_before, y) 

    y -= 0.3*cm 
    c.setFont("Helvetica-Bold", 12) 
    c.drawString(2*cm, y, t['pdf_findings_after']) 
    y -= 0.7*cm 
    c.setFont("Helvetica", 10) 
    y = write_findings(findings_after, y) 

    # Supabase Golden Rules
    y -= 0.5*cm
    c.setFont("Helvetica-Bold", 12)
    c.drawString(2*cm, y, t['pdf_golden_rules'])
    y -= 0.7*cm
    c.setFont("Helvetica", 10)
    
    rules = [
        "1. RLS (Row Level Security) ACTIVATED on all sensitive tables.",
        "2. Strict Isolation: No frontend query should access others' data.",
        "3. Authentication: Frontend uses 'anon' key, access limited by 'auth.uid()'.",
        "4. Multi-tenant (Pro): Use 'org_members' and 'is_org_member()' helpers."
    ]
    
    for rule in rules:
        c.drawString(2.5*cm, y, rule)
        y -= 0.5*cm
        if y < 3*cm:
            c.showPage()
            header(t['title'])
            y = height - 5.2*cm

    # Logs 
    y -= 0.5*cm
    c.setFont("Helvetica-Bold", 12)
    c.drawString(2*cm, y, t['pdf_logs'])
    y -= 0.7*cm
    c.setFont("Helvetica", 10) 
    if not logs:
        c.drawString(2*cm, y, "---")
    for line in logs[-30:]: 
        c.drawString(2*cm, y, ("- " + line)[:140]) 
        y -= 0.42*cm 
        if y < 3*cm: 
            c.showPage() 
            header(t['title']) 
            y = height - 5.2*cm 

    c.save() 


# ----------------------------- 
# UI Components
# ----------------------------- 
class ScannerTabFrame(ttk.Frame):
    def __init__(self, parent, scanner_type: str, log_callback, get_lang_func):
        super().__init__(parent, padding=12)
        self.scanner_type = scanner_type
        self.log = log_callback
        self.get_lang = get_lang_func
        
        # State
        self.target = tk.StringVar()
        self.findings_before: list[Finding] = []
        self.findings_after: list[Finding] = []
        self.metrics: list[MetricRow] = []

        self._build_ui()

    def _build_ui(self):
        # Input Section
        top = ttk.Frame(self)
        top.pack(fill="x", pady=(0, 15))
        
        self.lbl_input = ttk.Label(top, text="", style="Accent.TLabel")
        self.lbl_input.pack(side="left", padx=(0, 5))
        
        ttk.Entry(top, textvariable=self.target, width=45, font=FONTS["normal"]).pack(side="left", padx=(0, 10))
        
        self.btn_run = ttk.Button(top, text="", command=self.run_analysis, style="Accent.TButton")
        self.btn_run.pack(side="left", padx=5)
        
        self.btn_export = ttk.Button(top, text="", command=self.export_report, style="TButton")
        self.btn_export.pack(side="left", padx=5)

        # Split Main Area
        paned = ttk.PanedWindow(self, orient="horizontal")
        paned.pack(fill="both", expand=True)

        # Left: Findings
        left_frame = ttk.Frame(paned, style="Card.TFrame")
        paned.add(left_frame, weight=3)
        
        self.lbl_findings = ttk.Label(left_frame, text="", style="SubHeader.TLabel")
        self.lbl_findings.pack(anchor="w", padx=10, pady=5)
        
        self.tree_findings = ttk.Treeview(left_frame, columns=("sev", "cat", "title"), show="headings", height=12)
        self.tree_findings.pack(fill="both", expand=True, padx=10, pady=5)
        
        # Setup Tags for Colors
        self.tree_findings.tag_configure("Élevée", foreground=COLORS["accent_red"])
        self.tree_findings.tag_configure("Moyenne", foreground=COLORS["accent_gold"])
        self.tree_findings.tag_configure("Faible", foreground=COLORS["accent_cyan"])

        # Right: Metrics
        right_frame = ttk.Frame(paned, style="Card.TFrame")
        paned.add(right_frame, weight=1)
        
        self.lbl_metrics = ttk.Label(right_frame, text="", style="SubHeader.TLabel")
        self.lbl_metrics.pack(anchor="w", padx=10, pady=5)
        self.tree_metrics = ttk.Treeview(right_frame, columns=("cat", "red"), show="headings", height=12)
        self.tree_metrics.pack(fill="both", expand=True, padx=10, pady=5)
        
        self.tree_metrics.tag_configure("good", foreground=COLORS["accent_green"])
        
        self.refresh_text()

    def refresh_text(self):
        t = TRANSLATIONS[self.get_lang()]
        
        lbl_text = t['file_label'] if self.scanner_type == "SAST" else t['url_label']
        self.lbl_input.configure(text=lbl_text)
        
        self.btn_run.configure(text=t['btn_scan'])
        self.btn_export.configure(text=t['btn_pdf'])
        
        self.lbl_findings.configure(text=t['results_header'])
        self.lbl_metrics.configure(text=t['indicators_header'])
        
        self.tree_findings.heading("sev", text=t['col_severity'])
        self.tree_findings.heading("cat", text=t['col_category'])
        self.tree_findings.heading("title", text=t['col_title'])
        
        self.tree_metrics.heading("cat", text=t['col_category'])
        self.tree_metrics.heading("red", text=t['col_red'])

    def run_analysis(self):
        target_val = self.target.get()
        if not target_val:
            if self.scanner_type == "SAST": target_val = "Projet_Demo"
            elif self.scanner_type == "DAST": target_val = "http://demo.local"
            elif self.scanner_type == "IAST": target_val = "App_Runtime_Process"
            self.target.set(target_val)
            
        self.log(f"[{self.scanner_type}] Analyse lancée sur {target_val}...")
        self.findings_before = run_scanner_simulation(self.scanner_type, target_val)
        self.findings_after = [] # All fixed simulation
        
        self.log(f"[{self.scanner_type}] {len(self.findings_before)} vulnérabilités trouvées.")
        self._refresh_ui()

    def _refresh_ui(self):
        self.tree_findings.delete(*self.tree_findings.get_children())
        for f in self.findings_before:
            self.tree_findings.insert("", "end", values=(f.severity, f.category, f.title), tags=(f.severity,))
            
        self.metrics = summarize_metrics(self.findings_before, self.findings_after, SCANNER_CATEGORIES)
        self.tree_metrics.delete(*self.tree_metrics.get_children())
        for m in self.metrics:
            self.tree_metrics.insert("", "end", values=(m.category, f"{m.reduction_pct:.1f}%"), tags=("good",))

    def export_report(self):
        if not self.findings_before:
            messagebox.showwarning("Info", TRANSLATIONS[self.get_lang()]['msg_audit_first'])
            return
        path = filedialog.asksaveasfilename(title=f"Rapport {self.scanner_type}", defaultextension=".pdf", filetypes=[("PDF", "*.pdf")])
        if not path: return
        
        t = TRANSLATIONS[self.get_lang()]
        export_pdf(path, f"{t['pdf_report_title']} - {self.scanner_type}", self.target.get(), DEMO_LAB["author"], "Simulation / Audit",
                   self.findings_before, self.findings_after, self.metrics, [f"Scan {self.scanner_type} effectué."], self.get_lang())
        self.log(f"[{self.scanner_type}] Rapport PDF généré : {path}")
        messagebox.showinfo("Succès", t['msg_pdf_success'])


class App(tk.Tk): 
    def __init__(self): 
        super().__init__() 
        self.current_lang = tk.StringVar(value="FR")
        
        self.title("Suite de Sécurité Unifiée – Audit & Scanners") 
        self.geometry("1280x850") 
        self.minsize(1050, 650) 
        self.configure(bg=COLORS["bg_dark"])

        self._setup_theme()

        # Global State
        self.lab_name = DEMO_LAB["lab_name"] 
        self.author = DEMO_LAB["author"] 
        self.mode = tk.StringVar(value="Dry-run") 
        self.logs: list[str] = [] 
        self.findings_before: list[Finding] = [] 
        self.findings_after: list[Finding] = [] 
        self.metrics: list[MetricRow] = [] 
        self.scanner_tabs = []

        # Start with Login
        self.show_login()

    def show_login(self):
        self.login_frame = ttk.Frame(self, style="TFrame")
        self.login_frame.pack(fill="both", expand=True)
        
        # Center Container
        center_frame = ttk.Frame(self.login_frame, style="Card.TFrame", padding=40)
        center_frame.place(relx=0.5, rely=0.5, anchor="center")
        
        # Title
        ttk.Label(center_frame, text="IBRA SECURITY SUITE", style="Header.TLabel", font=("Segoe UI", 24, "bold")).pack(pady=(0, 20))
        ttk.Label(center_frame, text="Authentification", style="SubHeader.TLabel").pack(pady=(0, 20))
        
        # Email
        ttk.Label(center_frame, text="Email", style="TLabel").pack(anchor="w", pady=(0, 5))
        self.entry_email = ttk.Entry(center_frame, width=35, font=FONTS["normal"])
        self.entry_email.pack(pady=(0, 15))
        self.entry_email.insert(0, "admin") # Default for demo
        
        # Password
        ttk.Label(center_frame, text="Mot de passe", style="TLabel").pack(anchor="w", pady=(0, 5))
        self.entry_password = ttk.Entry(center_frame, width=35, show="•", font=FONTS["normal"])
        self.entry_password.pack(pady=(0, 20))
        self.entry_password.insert(0, "admin") # Default for demo
        
        # Button
        btn = ttk.Button(center_frame, text="Se connecter", command=self.check_login, style="Accent.TButton")
        btn.pack(fill="x", pady=10)
        
        # Bind Enter key
        self.bind('<Return>', lambda e: self.check_login())

    def check_login(self):
        email = self.entry_email.get()
        pwd = self.entry_password.get()
        
        if email == "admin" and pwd == "admin":
            self.unbind('<Return>')
            self.login_frame.destroy()
            self.show_main_app()
        else:
            messagebox.showerror("Erreur", "Identifiants invalides (Essayer admin/admin)")

    def show_main_app(self):
        # Header with Language Selector
        self._build_top_bar()

        # Main Container
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=20, pady=20)

        # Tabs
        self.tab_network = ttk.Frame(self.notebook, style="Card.TFrame")
        self.notebook.add(self.tab_network, text=" Audit Réseau ")
        
        self.tab_scanners = ttk.Frame(self.notebook, style="Card.TFrame")
        self.notebook.add(self.tab_scanners, text=" Scanners (SAST/DAST/IAST) ")

        self._build_network_ui()
        self._build_scanners_ui()
        self._load_network_demo()
        
        # Initial Translate
        self.change_language()

    def _setup_theme(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        
        # General configurations
        style.configure(".", background=COLORS["bg_dark"], foreground=COLORS["fg_light"], font=FONTS["normal"])
        style.configure("TFrame", background=COLORS["bg_dark"])
        style.configure("Card.TFrame", background=COLORS["bg_medium"]) # Lighter panels
        
        # Labels
        style.configure("TLabel", background=COLORS["bg_medium"], foreground=COLORS["fg_light"], font=FONTS["normal"])
        style.configure("Header.TLabel", background=COLORS["bg_medium"], foreground=COLORS["accent_cyan"], font=FONTS["header"])
        style.configure("SubHeader.TLabel", background=COLORS["bg_medium"], foreground=COLORS["accent_gold"], font=FONTS["subheader"])
        style.configure("Accent.TLabel", background=COLORS["bg_dark"], foreground=COLORS["accent_pink"], font=FONTS["subheader"])

        # Buttons
        style.configure("TButton", background=COLORS["bg_dark"], foreground=COLORS["fg_light"], borderwidth=0, focuscolor=COLORS["selection"])
        style.map("TButton", background=[("active", COLORS["selection"])], foreground=[("active", COLORS["accent_cyan"])])
        
        style.configure("Accent.TButton", background=COLORS["accent_cyan"], foreground=COLORS["bg_dark"], font=FONTS["tab"])
        style.map("Accent.TButton", background=[("active", COLORS["accent_green"])])

        # Notebook
        style.configure("TNotebook", background=COLORS["bg_dark"], tabmargins=[2, 5, 2, 0])
        style.configure("TNotebook.Tab", background=COLORS["bg_medium"], foreground=COLORS["fg_light"], padding=[15, 5], font=FONTS["tab"])
        style.map("TNotebook.Tab", background=[("selected", COLORS["accent_cyan"])], foreground=[("selected", COLORS["bg_dark"])])

        # Treeview
        style.configure("Treeview", background=COLORS["bg_dark"], foreground=COLORS["fg_light"], fieldbackground=COLORS["bg_dark"], borderwidth=0, font=FONTS["normal"], rowheight=25)
        style.configure("Treeview.Heading", background=COLORS["header_bg"], foreground=COLORS["accent_gold"], font=FONTS["tab"])
        style.map("Treeview", background=[("selected", COLORS["selection"])], foreground=[("selected", COLORS["accent_cyan"])])
        
        # PanedWindow
        style.configure("TPanedwindow", background=COLORS["bg_dark"])
        
        # Custom Scrollbar (approximation)
        style.configure("Vertical.TScrollbar", troughcolor=COLORS["bg_dark"], background=COLORS["selection"], borderwidth=0, arrowcolor=COLORS["fg_light"])

    def _build_top_bar(self):
        top = ttk.Frame(self, padding=5)
        top.pack(fill="x", anchor="e")
        
        # Info Button
        btn_info = ttk.Button(top, text="ℹ Info", command=self.show_info, style="Accent.TButton")
        btn_info.pack(side="left", padx=(0, 5))

        # LLM Pipeline Button
        btn_llm = ttk.Button(top, text="🤖 LLM Pipeline", command=self.show_llm_dashboard, style="Accent.TButton")
        btn_llm.pack(side="left", padx=(0, 15))

        ttk.Label(top, text="Language:", style="TLabel").pack(side="left", padx=5)
        lang_cb = ttk.Combobox(top, textvariable=self.current_lang, values=["FR", "EN", "AR"], width=5, state="readonly")
        lang_cb.pack(side="left", padx=5)
        lang_cb.bind("<<ComboboxSelected>>", lambda e: self.change_language())

    def show_info(self):
        info_win = tk.Toplevel(self)
        info_win.title("À propos")
        info_win.geometry("400x300")
        info_win.configure(bg=COLORS["bg_dark"])
        
        # Center the window
        x = self.winfo_x() + (self.winfo_width() // 2) - 200
        y = self.winfo_y() + (self.winfo_height() // 2) - 150
        info_win.geometry(f"+{x}+{y}")

        paddings = {'padx': 20, 'pady': 5}
        
        ttk.Label(info_win, text="Projet de Licence", style="SubHeader.TLabel", font=("Segoe UI", 14, "bold")).pack(pady=(30, 5))
        ttk.Label(info_win, text="Audit Sécurité Réseau", style="Header.TLabel", font=("Segoe UI", 16, "bold")).pack(pady=(0, 20))
        
        ttk.Label(info_win, text="Réalisé & développé par", style="TLabel").pack(**paddings)
        ttk.Label(info_win, text="IBRAHIMI BALAID", style="Accent.TLabel", font=("Segoe UI", 14, "bold")).pack(pady=(0, 15))
        
        ttk.Label(info_win, text="📧 ibrahimibalaid@gmail.com", style="TLabel").pack(**paddings)
        ttk.Label(info_win, text="📞 +212 6 61 86 35 76", style="TLabel").pack(**paddings)
        
        ttk.Button(info_win, text="Fermer", command=info_win.destroy, style="Accent.TButton").pack(pady=20)

    def show_llm_dashboard(self):
        win = tk.Toplevel(self)
        win.title("LLM Data Pipeline Dashboard")
        win.geometry("1000x700")
        win.configure(bg=COLORS["bg_dark"])
        
        # Header
        ttk.Label(win, text="Pipeline de Données LLM", style="Header.TLabel").pack(pady=10)
        
        # Tabs
        nb = ttk.Notebook(win)
        nb.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Tab 1: Code
        tab_code = ttk.Frame(nb, style="TFrame")
        nb.add(tab_code, text=" Code Source (Pipeline) ")
        
        txt_code = tk.Text(tab_code, font=FONTS["code"], bg=COLORS["header_bg"], fg=COLORS["fg_light"], relief="flat", padx=10, pady=10)
        txt_code.pack(fill="both", expand=True)
        
        try:
            with open("llm_demo.py", "r", encoding="utf-8") as f:
                txt_code.insert("1.0", f.read())
        except Exception as e:
            txt_code.insert("1.0", f"Erreur: {e}")
        txt_code.configure(state="disabled")
        
        # Tab 2: Execution
        tab_run = ttk.Frame(nb, style="TFrame")
        nb.add(tab_run, text=" Exécution & Logs ")
        
        ctrl_frame = ttk.Frame(tab_run, style="Card.TFrame", padding=10)
        ctrl_frame.pack(fill="x", padx=10, pady=10)
        
        lbl_status = ttk.Label(ctrl_frame, text="Prêt.", style="TLabel")
        lbl_status.pack(side="left", padx=10)
        
        txt_out = tk.Text(tab_run, font=FONTS["code"], bg="black", fg="#00FF00", relief="flat", padx=10, pady=10)
        txt_out.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        
        import threading
        import subprocess

        def run_thread():
            try:
                proc = subprocess.Popen(
                    ["python", "llm_demo.py"],
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                    cwd=".",
                    encoding="utf-8"
                )
                out, err = proc.communicate()
                
                def on_done():
                    if out: txt_out.insert("end", out)
                    if err: txt_out.insert("end", "\n[STDERR]\n" + err)
                    txt_out.see("end")
                    if proc.returncode == 0:
                        lbl_status.configure(text="Succès ✅")
                        messagebox.showinfo("Succès", "Pipeline OK")
                    else:
                        lbl_status.configure(text="Erreur ❌")
                
                win.after(0, on_done)
            except Exception as e:
                win.after(0, lambda: txt_out.insert("end", f"Erreur: {e}"))

        def start():
            lbl_status.configure(text="Exécution...")
            txt_out.delete("1.0", "end")
            txt_out.insert("1.0", "> Lancement...\n")
            threading.Thread(target=run_thread, daemon=True).start()

        ttk.Button(ctrl_frame, text="▶ Lancer", command=start, style="Accent.TButton").pack(side="right")

    def get_lang(self) -> str:
        return self.current_lang.get()

    def change_language(self):
        lang = self.get_lang()
        t = TRANSLATIONS[lang]
        
        self.title(t['title'])
        
        # Notebook tabs
        self.notebook.tab(0, text=t['tab_network'])
        self.notebook.tab(1, text=t['tab_scanners'])
        
        # Network Tab
        self.lbl_net_title.configure(text=t['audit_title'])
        self.lbl_net_lab.configure(text=f"{t['lab_label']} {self.lab_name}")
        self.btn_net_audit.configure(text=t['btn_audit'])
        self.btn_net_fix.configure(text=t['btn_fix'])
        self.btn_net_pdf.configure(text=t['btn_pdf'])
        
        self.lbl_net_devices.configure(text=t['devices_header'])
        self.lbl_net_config.configure(text=t['config_header'])
        self.lbl_net_vuln.configure(text=t['vuln_header'])
        self.lbl_net_metrics.configure(text=t['metrics_header'])
        self.lbl_net_logs.configure(text=t['logs_header'])
        
        self.tree.heading("vendor", text="Vendor") # Vendor is usually technical
        
        self.tbl.heading("before", text=t['col_before'])
        self.tbl.heading("after", text=t['col_after'])
        self.tbl.heading("red", text=t['col_red'])
        
        # Scanner Tabs
        # Nested notebook tabs
        self.scanner_nb.tab(0, text=t['scan_sast'])
        self.scanner_nb.tab(1, text=t['scan_dast'])
        self.scanner_nb.tab(2, text=t['scan_iast'])
        
        for tab in self.scanner_tabs:
            tab.refresh_text()

    def log(self, msg: str): 
        ts = datetime.now().strftime("%H:%M:%S") 
        line = f"{ts} | {msg}" 
        self.logs.append(line) 
        if hasattr(self, 'txt_logs'):
            self.txt_logs.configure(state="normal") 
            self.txt_logs.insert("end", line + "\n") 
            self.txt_logs.see("end") 
            self.txt_logs.configure(state="disabled") 

    def _build_network_ui(self):
        frm = ttk.Frame(self.tab_network, style="Card.TFrame", padding=15) 
        frm.pack(fill="x") 

        self.lbl_net_title = ttk.Label(frm, text="", style="Header.TLabel") 
        self.lbl_net_title.grid(row=0, column=0, sticky="w") 

        self.lbl_net_lab = ttk.Label(frm, text="", style="TLabel") 
        self.lbl_net_lab.grid(row=1, column=0, sticky="w", pady=(5,0)) 

        right = ttk.Frame(frm, style="Card.TFrame") 
        right.grid(row=0, column=1, rowspan=2, sticky="e") 
        
        ttk.Combobox(right, textvariable=self.mode, width=22, state="readonly", values=["Dry-run", "Apply"], font=FONTS["normal"]).pack(side="left", padx=5)
        self.btn_net_audit = ttk.Button(right, text="", command=self.run_network_audit, style="Accent.TButton")
        self.btn_net_audit.pack(side="left", padx=5)
        
        self.btn_net_fix = ttk.Button(right, text="", command=self.apply_network_corrections, style="TButton")
        self.btn_net_fix.pack(side="left", padx=5)
        
        self.btn_net_pdf = ttk.Button(right, text="", command=self.export_network_report, style="TButton")
        self.btn_net_pdf.pack(side="left", padx=5)
        
        frm.columnconfigure(0, weight=1)

        body = ttk.Frame(self.tab_network, style="Card.TFrame", padding=15) 
        body.pack(fill="both", expand=True) 

        paned = ttk.PanedWindow(body, orient="horizontal")
        paned.pack(fill="both", expand=True)

        left = ttk.Frame(paned, style="Card.TFrame")
        paned.add(left, weight=2)
        right_panel = ttk.Frame(paned, style="Card.TFrame")
        paned.add(right_panel, weight=1)

        self.lbl_net_devices = ttk.Label(left, text="", style="SubHeader.TLabel")
        self.lbl_net_devices.pack(anchor="w", pady=(0,5))
        
        self.tree = ttk.Treeview(left, columns=("vendor",), show="headings", height=5) 
        self.tree.heading("vendor", text="Vendor") 
        self.tree.pack(fill="x", pady=5) 
        self.tree.bind("<<TreeviewSelect>>", self.on_select_device) 

        self.lbl_net_config = ttk.Label(left, text="", style="SubHeader.TLabel")
        self.lbl_net_config.pack(anchor="w", pady=(10,5))
        
        self.txt_config = tk.Text(left, height=10, font=FONTS["code"], bg=COLORS["header_bg"], fg=COLORS["fg_light"], insertbackground=COLORS["accent_cyan"], relief="flat") 
        self.txt_config.pack(fill="both", expand=True, pady=5) 

        self.lbl_net_vuln = ttk.Label(left, text="", style="SubHeader.TLabel")
        self.lbl_net_vuln.pack(anchor="w", pady=(10,5))
        
        self.lst_findings = tk.Listbox(left, height=8, font=FONTS["normal"], bg=COLORS["header_bg"], fg=COLORS["fg_light"], relief="flat", selectbackground=COLORS["selection"]) 
        self.lst_findings.pack(fill="both", expand=True, pady=5)

        self.lbl_net_metrics = ttk.Label(right_panel, text="", style="SubHeader.TLabel")
        self.lbl_net_metrics.pack(anchor="w", pady=(0,5), padx=10)
        
        self.tbl = ttk.Treeview(right_panel, columns=("before", "after", "red"), show="headings", height=8) 
        self.tbl.column("before", width=40, anchor="center") 
        self.tbl.column("after", width=40, anchor="center") 
        self.tbl.column("red", width=60, anchor="center") 
        self.tbl.pack(fill="x", pady=5, padx=10)

        self.lbl_net_logs = ttk.Label(right_panel, text="", style="SubHeader.TLabel")
        self.lbl_net_logs.pack(anchor="w", pady=(10,5), padx=10)
        
        self.txt_logs = tk.Text(right_panel, height=15, font=FONTS["code"], state="disabled", bg=COLORS["header_bg"], fg=COLORS["accent_green"], relief="flat") 
        self.txt_logs.pack(fill="both", expand=True, pady=5, padx=10)

    def _load_network_demo(self): 
        self.tree.delete(*self.tree.get_children()) 
        for d in DEMO_LAB["devices"]: 
            self.tree.insert("", "end", iid=d["hostname"], values=(d["vendor"],)) 
        if DEMO_LAB["devices"]: 
            self.tree.selection_set(DEMO_LAB["devices"][0]["hostname"]) 
            self.on_select_device() 
        self.log("Réseau: Lab chargé.")

    def get_selected_device(self): 
        sel = self.tree.selection() 
        if not sel: return None 
        hostname = sel[0] 
        for d in DEMO_LAB["devices"]: 
            if d["hostname"] == hostname: return d 
        return None 

    def on_select_device(self, event=None): 
        d = self.get_selected_device() 
        if d: 
            self.txt_config.delete("1.0", "end") 
            self.txt_config.insert("1.0", d["config"]) 

    def run_network_audit(self):
        self.findings_before.clear() 
        self.findings_after.clear() 
        self.lst_findings.delete(0, "end") 
        
        dsel = self.get_selected_device()
        if dsel: dsel["config"] = self.txt_config.get("1.0", "end").strip() + "\n"

        self.log("Audit Réseau démarré.")
        for d in DEMO_LAB["devices"]:
            f = audit_device_config(d["hostname"], d["vendor"], d["config"])
            self.findings_before.extend(f)
        
        self.findings_after = [Finding(**{**f.__dict__, "status": "planned"}) for f in self.findings_before]
        self._refresh_network_views()

    def apply_network_corrections(self):
        if not self.findings_before: return
        
        if "Apply" not in self.mode.get():
            self.log("Mode Dry-run: corrections non appliquées.")
            return

        self.log("Application corrections réseau...")
        for d in DEMO_LAB["devices"]:
            d["config"] = apply_safe_transformations(d["config"])
        
        if self.get_selected_device(): self.on_select_device()
        
        self.findings_after.clear()
        for d in DEMO_LAB["devices"]:
            f = audit_device_config(d["hostname"], d["vendor"], d["config"])
            self.findings_after.extend([Finding(**{**x.__dict__, "status": "applied"}) for x in f])
        
        self._refresh_network_views()
        self.log("Corrections appliquées.")

    def _refresh_network_views(self):
        self.lst_findings.delete(0, "end")
        for f in self.findings_before:
            self.lst_findings.insert("end", f"[{f.severity}] {f.device} : {f.title}")
            
        self.metrics = summarize_metrics(self.findings_before, self.findings_after, NETWORK_CATEGORIES)
        self.tbl.delete(*self.tbl.get_children())
        for r in self.metrics:
            self.tbl.insert("", "end", values=(r.before, r.after, f"{r.reduction_pct:.1f}%"))

    def export_network_report(self):
        if not self.findings_before: return
        path = filedialog.asksaveasfilename(title="PDF Réseau", defaultextension=".pdf", filetypes=[("PDF", "*.pdf")])
        if path:
            t = TRANSLATIONS[self.get_lang()]
            export_pdf(path, t['pdf_report_title'], self.lab_name, self.author, self.mode.get(),
                       self.findings_before, self.findings_after, self.metrics, self.logs, self.get_lang())
            self.log(f"PDF généré: {path}")
            messagebox.showinfo("OK", t['msg_pdf_success'])

    def _build_scanners_ui(self):
        # Nested Notebook
        self.scanner_nb = ttk.Notebook(self.tab_scanners)
        self.scanner_nb.pack(fill="both", expand=True, padx=5, pady=5)
        
        # SAST
        t1 = ScannerTabFrame(self.scanner_nb, "SAST", self.log, self.get_lang)
        self.scanner_nb.add(t1, text=" SAST (Code) ")
        self.scanner_tabs.append(t1)
        
        # DAST
        t2 = ScannerTabFrame(self.scanner_nb, "DAST", self.log, self.get_lang)
        self.scanner_nb.add(t2, text=" DAST (Web) ")
        self.scanner_tabs.append(t2)
        
        # IAST
        t3 = ScannerTabFrame(self.scanner_nb, "IAST", self.log, self.get_lang)
        self.scanner_nb.add(t3, text=" IAST (Runtime) ")
        self.scanner_tabs.append(t3)


if __name__ == "__main__": 
    App().mainloop()
