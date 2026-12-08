import os
import shutil
import subprocess

# Ensure target directories exist
os.makedirs("resumes_pdf", exist_ok=True)
os.makedirs(".chromium_tmp", exist_ok=True)

# -------------------------------------------------------------
# ATS-FRIENDLY 1-PAGE RESUME RENDERER
# - Pure single-column semantic layout for strict ATS parsing
# - Block separation so dates & locations stay paired in pdftotext
# - Inline Issued Dates on certifications so dates never detach
# - Readable plain-text URLs + clickable hyperlinks
# -------------------------------------------------------------
def render_ats_1page_resume(data):
    # Education HTML
    edu_html = ""
    for school in data["education"]:
        edu_html += f"""
  <div class="block-entry">
    <div class="entry-row">
      <span class="entry-title">{school['institution']}</span>
      <span class="entry-location">{school['location']}</span>
    </div>
    <div class="entry-subrow">
      <span class="entry-degree">{school['degree']}</span>
      <span class="entry-date">{school['period']}</span>
    </div>
  </div>"""

    # Skills HTML
    skills_html = ""
    for label, val in data["skills"]:
        skills_html += f"""
  <div class="skill-item"><span class="skill-label">{label}:</span> {val}</div>"""

    # Experience HTML
    exp_html = ""
    for exp in data.get("experience", []):
        bullets = "".join([f"<li>{b}</li>" for b in exp["bullets"]])
        exp_html += f"""
  <div class="block-entry">
    <div class="entry-row">
      <span class="entry-title">{exp['role']}, {exp['company']}</span>
      <span class="entry-period">{exp['period']}</span>
    </div>
    <ul class="bullets">
      {bullets}
    </ul>
  </div>"""

    # Projects HTML
    proj_html = ""
    for p in data["projects"]:
        link_str = f"""<a href="{p.get('link', '#')}" target="_blank" class="proj-link">{p.get('badge', '')}</a>""" if p.get('badge') else ""
        bullets = "".join([f"<li>{b}</li>" for b in p["bullets"]])
        proj_html += f"""
  <div class="block-entry">
    <div class="entry-row">
      <span class="entry-title">{p['name']}</span>
      <span class="entry-location">{link_str}</span>
    </div>
    <ul class="bullets">
      {bullets}
    </ul>
  </div>"""

    # Certifications HTML (inline issued date for 100% ATS fidelity)
    certs_html = ""
    for cert in data["certs"]:
        certs_html += f"""
    <li>{cert['text']} <span class="cert-issued">{cert['issued']}</span></li>"""

    exp_section = f"""
<!-- Professional Experience -->
<div class="section">
  <div class="section-title">PROFESSIONAL EXPERIENCE</div>
  {exp_html}
</div>""" if exp_html else ""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{data['name']} - {data['role_title']}</title>
<style>
  @page {{
    size: letter;
    margin: 0.30in 0.44in 0.30in 0.44in;
  }}
  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }}
  body {{
    font-family: "Times New Roman", Times, Georgia, serif;
    color: #000000;
    background: #ffffff;
    font-size: 9pt;
    line-height: 1.26;
    -webkit-print-color-adjust: exact;
  }}
  a {{
    color: #000000;
    text-decoration: none;
  }}
  .header {{
    text-align: center;
    margin-bottom: 4px;
  }}
  .name {{
    font-size: 20pt;
    font-weight: bold;
    letter-spacing: 0.5px;
    margin-bottom: 1.5px;
  }}
  .role-title {{
    font-size: 9.4pt;
    font-weight: bold;
    margin-bottom: 2px;
  }}
  .contact-line {{
    font-size: 8.7pt;
    margin-bottom: 1.5px;
  }}
  .links-line {{
    font-size: 8.7pt;
  }}
  .links-line a {{
    color: #003366;
  }}
  .summary {{
    margin-top: 4px;
    margin-bottom: 5px;
    text-align: justify;
    font-size: 8.75pt;
    line-height: 1.25;
  }}
  .section {{
    margin-top: 5px;
  }}
  .section-title {{
    font-size: 9.6pt;
    font-weight: bold;
    text-transform: uppercase;
    letter-spacing: 0.4px;
    border-bottom: 0.75pt solid #000000;
    padding-bottom: 1px;
    margin-bottom: 3.5px;
  }}
  .block-entry {{
    margin-bottom: 4.5px;
  }}
  .block-entry:last-child {{
    margin-bottom: 0;
  }}
  .entry-row {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    font-size: 8.85pt;
  }}
  .entry-title {{
    font-weight: bold;
  }}
  .entry-location {{
    font-weight: bold;
    text-align: right;
    white-space: nowrap;
  }}
  .entry-period {{
    font-style: italic;
    text-align: right;
    white-space: nowrap;
  }}
  .proj-link {{
    color: #003366;
    font-weight: bold;
    font-size: 8.4pt;
  }}
  .entry-subrow {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    font-size: 8.7pt;
  }}
  .entry-degree {{
    font-style: normal;
  }}
  .entry-date {{
    font-style: normal;
    text-align: right;
    white-space: nowrap;
  }}
  .skill-item {{
    font-size: 8.6pt;
    line-height: 1.24;
    margin-bottom: 1.8px;
  }}
  .skill-label {{
    font-weight: bold;
  }}
  ul.bullets {{
    list-style-type: disc;
    padding-left: 14px;
    margin-top: 1px;
    margin-bottom: 0;
  }}
  ul.bullets li {{
    font-size: 8.65pt;
    line-height: 1.24;
    margin-bottom: 1.5px;
    text-align: justify;
  }}
  ul.bullets li:last-child {{
    margin-bottom: 0;
  }}
  .cert-issued {{
    font-style: italic;
    color: #222222;
  }}
</style>
</head>
<body>

<!-- Header -->
<div class="header">
  <div class="name">{data['name']}</div>
  <div class="role-title">{data['role_title']}</div>
  <div class="contact-line">+91 9385931709 &nbsp;|&nbsp; <a href="mailto:dhaya3486@gmail.com">dhaya3486@gmail.com</a> &nbsp;|&nbsp; Coimbatore, India</div>
  <div class="links-line">
    <a href="https://linkedin.com/in/dhaya05" target="_blank">linkedin.com/in/dhaya05</a> &nbsp;|&nbsp;
    <a href="https://github.com/DHAYALANKANIAPPAN" target="_blank">github.com/DHAYALANKANIAPPAN</a> &nbsp;|&nbsp;
    <a href="https://dhayalankaniappan.github.io/Portfolio/" target="_blank">dhayalankaniappan.github.io/Portfolio</a>
  </div>
</div>

<!-- Summary -->
<div class="summary">
  {data['summary']}
</div>

<!-- Education -->
<div class="section">
  <div class="section-title">EDUCATION</div>
  {edu_html}
</div>

<!-- Technical Skills -->
<div class="section">
  <div class="section-title">TECHNICAL SKILLS</div>
  {skills_html}
</div>
{exp_section}
<!-- Projects -->
<div class="section">
  <div class="section-title">PROJECTS</div>
  {proj_html}
</div>

<!-- Certifications & Achievements -->
<div class="section">
  <div class="section-title">CERTIFICATIONS &amp; ACHIEVEMENTS</div>
  <ul class="bullets">
    {certs_html}
  </ul>
</div>

</body>
</html>
"""

# Shared Education list for Dhayalan K
common_education = [
    {
        "institution": "Sri Shakthi Institute of Engineering and Technology",
        "location": "Coimbatore, TN",
        "degree": "Bachelor of Engineering in Computer Science and Engineering (Cyber Security) - CGPA: 8.21",
        "period": "Sep. 2024 – May 2028"
    },
    {
        "institution": "Bharathi Matric Higher Secondary School",
        "location": "Tiruppur, TN",
        "degree": "HSE - Higher Secondary School - Grade: 82%",
        "period": "Jun. 2022 – Mar 2024"
    },
    {
        "institution": "RGM Matric Higher Secondary School",
        "location": "Tiruppur, TN",
        "degree": "SSLC - Secondary School - Grade: 81%",
        "period": "Jun. 2018 – Apr 2022"
    }
]

all_languages = "Go (Golang), Python, Java, C, Rust, Dart, JavaScript, SQL, Bash, HTML5, CSS3"
data_bigdata_skill = "Apache Spark (PySpark), Databricks (Delta Lake, Unity Catalog, Workflows, Genie)"

# Merged Data Engineering / PySpark / Go / Databricks project block
databricks_go_project = {
    "name": "Databricks Cloud Data Pipelines & Concurrent Go Execution Engine",
    "badge": "PySpark · Databricks · Go",
    "link": "https://github.com/DHAYALANKANIAPPAN",
    "bullets": [
        "<b>PySpark &amp; Go Data Pipeline:</b> Processed large datasets using PySpark DataFrames and SQL APIs, passing processed outputs into lightweight Go (Golang) services with goroutines for fast, concurrent downstream execution.",
        "<b>Databricks Workflows &amp; Governance:</b> Built cloud data pipelines on Databricks using Delta Lake, Unity Catalog metadata/governance, automated jobs/widgets, and a conversational assistant powered by Databricks Genie."
    ]
}

# -------------------------------------------------------------
# 1. DEVOPS & CLOUD INFRASTRUCTURE RESUME (Primary 1-Page ATS)
# -------------------------------------------------------------
devops_resume_data = {
    "filename": "Dhayalan_K_DevOps_Engineer_Resume",
    "name": "DHAYALAN K",
    "role_title": "DevOps Engineer | AWS, Ansible, Docker, Linux Systems, Go (Golang), PySpark & Databricks",
    "summary": "DevOps and Cloud Systems Engineer with hands-on experience in Infrastructure as Code (IaC), multi-node Linux server automation, container orchestration, continuous delivery pipelines, and network security tooling. Skilled in managing production deployments with Ansible, Docker, AWS ECS Fargate, CloudFormation, and AWS CDK, alongside building concurrent Go (Golang) microservices, PySpark/Databricks workflows, custom transport protocols (Z-Protocol), and vulnerability auditors (Narcox).",
    "education": common_education,
    "skills": [
        ("Languages", all_languages),
        ("Data Engineering & Big Data", data_bigdata_skill),
        ("Infrastructure as Code & Cloud", "Ansible (Playbooks, Roles, Handlers), AWS (Amazon ECS Fargate, AWS CDK, CloudFormation, EC2, S3, IAM, VPC, CloudWatch)"),
        ("Containers, CI/CD & Observability", "Docker, Docker Compose, Containerd, GitHub Actions, Automated Pipelines, Prometheus Node Exporter, Zero-Downtime Rollouts"),
        ("Linux & Systems Security", "Ubuntu, Debian, systemd, UFW Firewall, SSH Hardening, Raw Sockets, TCP/UDP, Scapy, DNS, Caddy/Nginx")
    ],
    "experience": [
        {
            "role": "DevOps & Cloud Systems Developer",
            "company": "Independent Systems & Open Source",
            "period": "2025 – Present, Coimbatore",
            "bullets": [
                "Containerized production workloads on Amazon ECS with Fargate and auto scaling, earning the AWS ECS Knowledge Badge.",
                "Engineered automated CI/CD deployment pipelines using AWS CDK and declarative CloudFormation stacks.",
                "Created modular Ansible playbooks for rapid Linux server provisioning, SSH security, and UFW firewall enforcement."
            ]
        },
        {
            "role": "Systems, Data & Automation Engineer",
            "company": "Systems Engineering Lab",
            "period": "2024 – Present, Coimbatore",
            "bullets": [
                "<b>PySpark &amp; Go Data Pipeline:</b> Processed large datasets using PySpark DataFrames and SQL APIs, passing processed outputs into lightweight Go (Golang) services with goroutines for fast, concurrent downstream execution.",
                "<b>Databricks Workflows &amp; Governance:</b> Built cloud data pipelines on Databricks using Delta Lake, Unity Catalog metadata/governance, automated jobs/widgets, and a conversational assistant powered by Databricks Genie."
            ]
        }
    ],
    "projects": [
        {
            "name": "Ansible Fleet Provisioning & Linux Server Hardening",
            "badge": "github.com/DHAYALANKANIAPPAN/Ansible",
            "link": "https://github.com/DHAYALANKANIAPPAN/Ansible",
            "bullets": [
                "Built playbook-driven multi-node Linux provisioning with modular YAML roles, variable isolation, and 100% idempotent execution in under 2 minutes.",
                "Automated UFW default-deny firewall policies and SSH key-only hardening across Ubuntu/Debian server nodes. Stack: Ansible, YAML, Linux, Bash, UFW."
            ]
        },
        {
            "name": "Z-Protocol Wire Transport Engine",
            "badge": "github.com/DHAYALANKANIAPPAN/Z-Protocol",
            "link": "https://github.com/DHAYALANKANIAPPAN/Z-Protocol",
            "bullets": [
                "Engineered a Layer-4 binary networking protocol from scratch on raw Python sockets with a custom 16-byte header, 3-way handshake state machine (SYN/SYN-ACK/ACK), and sequence numbering.",
                "Implemented CRC32 payload checksum verification and length-prefixed framing to ensure packet ordering and wire integrity. Stack: Python, Raw Sockets, Binary Framing, CRC32."
            ]
        },
        {
            "name": "Narcox Network Vulnerability Auditor",
            "badge": "github.com/DHAYALANKANIAPPAN/Narcox",
            "link": "https://github.com/DHAYALANKANIAPPAN/Narcox",
            "bullets": [
                "Built an asynchronous multi-threaded network scanner (250-thread socket pool) for high-speed /24 subnet footprinting, TCP/UDP banner grabbing, and service fingerprinting.",
                "Implemented heuristic CVE correlation and automated JSON risk audit reporting for infrastructure security checks. Stack: Python, Scapy, Multithreading, Network Security."
            ]
        }
    ],
    "certs": [
        {"text": "<b>Techraga Hackathon Winners</b> — KPRCAS.", "issued": "Issued Sep 2026."},
        {"text": "<b>Amazon ECS Knowledge Badge Assessment</b> — Amazon Web Services (AWS), Credly Official Badge.", "issued": "Issued Aug 2026."},
        {"text": "<b>Deploying a CI/CD Pipeline with a Managed Deployment Stage using AWS CDK</b> — AWS Skill Builder Official Lab.", "issued": "Issued Oct 2026."},
        {"text": "<b>Using AWS CloudFormation for Automation</b> — AWS Skill Builder Official Lab.", "issued": "Issued Sep 2026."},
        {"text": "<b>Cloud Game Development Knowledge Badge</b> — Amazon Web Services (AWS), Credly Official Badge.", "issued": "Issued Sep 2026."},
        {"text": "<b>10+ AWS Skill Builder Deep-Dive Modules</b> — ECS Security, Networking, Observability, Auto Scaling & Deployments.", "issued": "Issued Nov 2026."}
    ]
}

# -------------------------------------------------------------
# 2. FULL-STACK DEVELOPER RESUME DATA (1-Page ATS)
# -------------------------------------------------------------
full_stack_resume_data = {
    "filename": "Dhayalan_K_Full_Stack_Developer_Resume",
    "name": "DHAYALAN K",
    "role_title": "Full-Stack Software Engineer | Go (Golang), Python, React, Node.js, PySpark & Databricks",
    "summary": "Full-Stack Software Engineer with practical experience across modern frontend interfaces (React, Tailwind CSS, Mithril.js), concurrent backend microservices (Go/Golang, Node.js, Express, Java, Python), database engineering (MongoDB, MySQL, Delta Lake), and big-data workflows (Apache Spark/PySpark, Databricks). Built production web applications, automated cloud data pipelines, and containerized services with Docker and AWS ECS.",
    "education": common_education,
    "skills": [
        ("Languages", all_languages),
        ("Data Engineering & Big Data", data_bigdata_skill),
        ("Frontend Engineering", "React (v18+), Hooks, Context API, Next.js, Tailwind CSS, Mithril.js, DOM Telemetry"),
        ("Backend & Databases", "Node.js, Express.js, Go Goroutines, RESTful APIs, JWT Auth, MongoDB (92% Merit), MySQL"),
        ("DevOps & Cloud", "Docker, Docker Compose, AWS (ECS, CDK, CloudFormation), GitHub Actions, Linux, Nginx, Postman")
    ],
    "experience": [
        {
            "role": "Full-Stack Software Engineer",
            "company": "Web Platforms & Open Source Systems",
            "period": "2024 – Present, Coimbatore",
            "bullets": [
                "Architected responsive, database-backed web applications using React, Node.js, Express, MongoDB, and Go microservices.",
                "Built cloud data pipelines on Databricks with PySpark DataFrames, Unity Catalog governance, and concurrent Go execution layers.",
                "Designed RESTful APIs with input validation, JWT token verification, and structured error-handling middleware."
            ]
        },
        {
            "role": "Systems & Automation Engineer",
            "company": "Independent Systems Lab",
            "period": "2025 – Present, Coimbatore",
            "bullets": [
                "Containerized multi-tier full-stack workloads using Docker and Amazon ECS, standardizing environment parity across deployments.",
                "Automated filesystem maintenance, background daemons, and CI/CD pipelines using Python, Go, and Bash."
            ]
        }
    ],
    "projects": [
        databricks_go_project,
        {
            "name": "EV_Share Smart Charging Platform & Shahihennaholic Storefront",
            "badge": "github.com/DHAYALANKANIAPPAN/EV_Share",
            "link": "https://github.com/DHAYALANKANIAPPAN/EV_Share",
            "bullets": [
                "Developed EV_Share full-stack EV charging platform (React, Node.js, Express, MongoDB atomic slot locking, Mapbox geolocation) and Shahihennaholic responsive storefront with LocalStorage cart persistence."
            ]
        },
        {
            "name": "Flarum Community Platform & FLARUM1 Extension",
            "badge": "github.com/DHAYALANKANIAPPAN/FLARUM1",
            "link": "https://github.com/DHAYALANKANIAPPAN/FLARUM1",
            "bullets": [
                "Authored decoupled JavaScript frontend extension hooking into Mithril.js component mounts and tuned MySQL query indexes for concurrent sessions."
            ]
        }
    ],
    "certs": [
        {"text": "<b>Certificate of Merit: Java + Mongo DB (92% Score)</b> — Hazhtech Career Development Centre / IACT.", "issued": "Issued Sep 2026."},
        {"text": "<b>Amazon ECS Knowledge Badge Assessment</b> — Amazon Web Services (AWS), Credly Official Badge.", "issued": "Issued Aug 2026."},
        {"text": "<b>Deploying a CI/CD Pipeline with AWS CDK</b> — AWS Skill Builder Official Lab.", "issued": "Issued Oct 2026."},
        {"text": "<b>Techraga Hackathon Winners</b> — KPRCAS.", "issued": "Issued Sep 2026."},
        {"text": "<b>Yukthi CTF 2.0 (National CTF)</b> — Tamil Nadu Police & Selfmade Ninja Academy.", "issued": "Issued Sep 2026."},
        {"text": "<b>10+ AWS Skill Builder Deep-Dive Modules</b> — ECS, networking, observability, auto scaling.", "issued": "Issued Nov 2026."}
    ]
}

# -------------------------------------------------------------
# 3. MERN STACK DEVELOPER RESUME DATA (1-Page ATS)
# -------------------------------------------------------------
mern_resume_data = {
    "filename": "Dhayalan_K_MERN_Stack_Developer_Resume",
    "name": "DHAYALAN K",
    "role_title": "MERN Stack & Backend Engineer | MongoDB, Express.js, React, Node.js, Go & Databricks",
    "summary": "MERN Stack Developer with hands-on expertise in constructing scalable single-page React applications, asynchronous Node.js/Express REST APIs, and MongoDB NoSQL schemas (92% Merit Score). Augmented with concurrent Go (Golang) backend services and big-data processing via Apache Spark (PySpark) and Databricks (Delta Lake, Unity Catalog).",
    "education": common_education,
    "skills": [
        ("Languages", all_languages),
        ("MERN Stack", "MongoDB (Atlas, Mongoose, Aggregation, Indexing — 92% Score), Express.js, React (v18+, Hooks, Context), Node.js"),
        ("Data Engineering & Big Data", data_bigdata_skill),
        ("DevOps & Tooling", "Docker, Docker Compose, AWS ECS, GitHub Actions, Tailwind CSS, Next.js, Postman, Vite, Linux")
    ],
    "experience": [
        {
            "role": "Full-Stack MERN Developer",
            "company": "Web Platforms & Open Source Systems",
            "period": "2024 – Present, Coimbatore",
            "bullets": [
                "Built responsive web applications using React, Node.js, Express, and MongoDB with optimistic atomic locking and JWT sessions.",
                "Processed analytical telemetry using PySpark DataFrames and Databricks Delta Lake, feeding downstream Go API services.",
                "Engineered client-side state persistence workflows with LocalStorage and custom modular JavaScript extensions."
            ]
        },
        {
            "role": "Systems & Automation Engineer",
            "company": "Systems Engineering Lab",
            "period": "2024 – Present, Coimbatore",
            "bullets": [
                "Containerized multi-tier MERN stack workloads using Docker Compose, ensuring environment parity across staging and production.",
                "Automated database maintenance and backup scripts using Node.js, Python, and Bash."
            ]
        }
    ],
    "projects": [
        {
            "name": "EV_Share Smart Charging Station Platform",
            "badge": "github.com/DHAYALANKANIAPPAN/EV_Share",
            "link": "https://github.com/DHAYALANKANIAPPAN/EV_Share",
            "bullets": [
                "Built full-stack EV charging sharing network (React, Node.js, Express, MongoDB) featuring Mapbox/Leaflet geolocation and atomic slot locking preventing double-booking."
            ]
        },
        databricks_go_project,
        {
            "name": "Shahihennaholic Storefront & FLARUM1 Extension",
            "badge": "github.com/DHAYALANKANIAPPAN/FLARUM1",
            "link": "https://github.com/DHAYALANKANIAPPAN/FLARUM1",
            "bullets": [
                "Built responsive catalog with LocalStorage cart sync & WhatsApp order payload dispatch, plus modular FLARUM1 JavaScript UI extension."
            ]
        }
    ],
    "certs": [
        {"text": "<b>Certificate of Merit: Java + Mongo DB (92% Score)</b> — Hazhtech Career Development Centre / IACT.", "issued": "Issued Sep 2026."},
        {"text": "<b>Amazon ECS Knowledge Badge Assessment</b> — Amazon Web Services (AWS), Credly Official Badge.", "issued": "Issued Aug 2026."},
        {"text": "<b>Deploying a CI/CD Pipeline with AWS CDK</b> — AWS Skill Builder Official Lab.", "issued": "Issued Oct 2026."},
        {"text": "<b>Techraga Hackathon Winners</b> — KPRCAS.", "issued": "Issued Sep 2026."},
        {"text": "<b>Yukthi CTF 2.0 (National CTF)</b> — Tamil Nadu Police & Selfmade Ninja Academy.", "issued": "Issued Sep 2026."},
        {"text": "<b>10+ AWS Skill Builder Deep-Dive Modules</b> — ECS, networking, observability, auto scaling.", "issued": "Issued Nov 2026."}
    ]
}

# -------------------------------------------------------------
# 4. CYBER SECURITY RESUME DATA (1-Page ATS)
# -------------------------------------------------------------
security_resume_data = {
    "filename": "Dhayalan_K_Cyber_Security_Resume",
    "name": "DHAYALAN K",
    "role_title": "Cybersecurity & Cloud Security Engineer | Network Defense, Vaults, Linux Hardening & Data Governance",
    "summary": "Cybersecurity Engineering student with hands-on experience in national 24-hour Capture The Flag (CTF) competitions (Tamil Nadu Police Yukthi CTF 2.0, Amrita L3m0n CTF, REC HackTiVate), cloud credential security (AWS IAM Airlock), Linux kiosk sandboxing (LinuxSEB-Builder), network vulnerability scanning (Narcox), and Unity Catalog data governance on Databricks.",
    "education": common_education,
    "skills": [
        ("Languages", all_languages),
        ("Security & Recon Tools", "Wireshark, Nmap, Scapy, Raw Sockets, Network Vulnerability Auditing, Cryptographic Vaults (AES-256-GCM)"),
        ("Host Hardening & Sandboxing", "Linux Security (Ubuntu/Debian), UFW Firewall, SSH Hardening, cgroups, Kiosk Sandboxing, Ansible Hardening"),
        ("Data Governance & Cloud", "AWS IAM / Boto3 / STS, Amazon ECS, " + data_bigdata_skill)
    ],
    "experience": [
        {
            "role": "Systems & Security Tools Builder",
            "company": "CTF Competitions & Systems Lab",
            "period": "2024 – Present, Coimbatore",
            "bullets": [
                "Built Airlock (AES-256 AWS access key quarantine vault with ephemeral STS tokens) and Narcox (250-thread network vulnerability auditor).",
                "Engineered LinuxSEB-Builder (hardened Safe Exam Browser kiosk sandbox on Linux using cgroups, TTY masking, and iptables egress rules).",
                "Competed in national 24-hour CTFs: Tamil Nadu Police Yukthi CTF 2.0, Amrita L3m0n CTF, and Rajalakshmi HackTiVate."
            ]
        },
        {
            "role": "DevOps & Data Governance Developer",
            "company": "Independent Systems & Open Source",
            "period": "2025 – Present, Coimbatore",
            "bullets": [
                "Implemented Unity Catalog metadata/governance and automated workflows on Databricks alongside PySpark and Go concurrent pipelines.",
                "Automated multi-node Linux server security baselines, SSH hardening, and UFW default-deny firewall policies via Ansible."
            ]
        }
    ],
    "projects": [
        {
            "name": "Airlock AWS Key Vault & Narcox Vulnerability Auditor",
            "badge": "github.com/DHAYALANKANIAPPAN/Narcox",
            "link": "https://github.com/DHAYALANKANIAPPAN/Narcox",
            "bullets": [
                "Airlock isolates root AWS IAM credentials in an AES-256-GCM vault issuing ephemeral STS tokens; Narcox executes 250-thread subnet scanning and heuristic CVE mapping."
            ]
        },
        {
            "name": "LinuxSEB-Builder Sandbox & Z-Protocol Wire Transport",
            "badge": "github.com/DHAYALANKANIAPPAN/LinuxSEB-Builder",
            "link": "https://github.com/DHAYALANKANIAPPAN/LinuxSEB-Builder",
            "bullets": [
                "Automated Linux kiosk confinement trapping kernel shortcuts and TTY switches, plus Z-Protocol Layer-4 raw socket transport with CRC32 checksums."
            ]
        },
        databricks_go_project
    ],
    "certs": [
        {"text": "<b>Yukthi CTF 2.0 (National CTF)</b> — Tamil Nadu Police & Selfmade Ninja Academy.", "issued": "Issued Sep 2026."},
        {"text": "<b>0xTi - HackTiVate 24-Hour CTF</b> — Rajalakshmi Engineering College, Chennai.", "issued": "Issued Sep 2026."},
        {"text": "<b>L3m0n CTF 2025 (24-Hour CTF)</b> — Amrita Vishwa Vidyapeetham.", "issued": "Issued Sep 2026."},
        {"text": "<b>Techraga Hackathon Winners</b> — KPRCAS.", "issued": "Issued Sep 2026."},
        {"text": "<b>Amazon ECS Knowledge Badge Assessment</b> — Amazon Web Services (AWS), Credly Official Badge.", "issued": "Issued Aug 2026."},
        {"text": "<b>Deploying a CI/CD Pipeline with AWS CDK</b> — AWS Skill Builder Official Lab.", "issued": "Issued Oct 2026."}
    ]
}

# -------------------------------------------------------------
# 5. FRONTEND DEVELOPER RESUME DATA (1-Page ATS)
# -------------------------------------------------------------
frontend_resume_data = {
    "filename": "Dhayalan_K_Frontend_Developer_Resume",
    "name": "DHAYALAN K",
    "role_title": "Frontend & UI Systems Engineer | React, TypeScript, JavaScript (ES6+), Tailwind CSS & Go/Data UI",
    "summary": "Frontend Engineer focused on building responsive, high-performance web interfaces and interactive dashboards using React (v18+), TypeScript, JavaScript (ES6+), Tailwind CSS, and Next.js. Experienced in shipping real-world e-commerce storefronts, modular UI extensions (FLARUM1), geospatial charging maps (EV_Share), and conversational/analytics interfaces backed by Databricks Genie and Go microservices.",
    "education": common_education,
    "skills": [
        ("Languages", all_languages),
        ("Frameworks & UI", "React (v18+), Hooks, Context API, Next.js, Tailwind CSS, Mithril.js, Mapbox/Leaflet, Responsive Grid"),
        ("State, Data & Storage", "LocalStorage, JSON Serialization, " + data_bigdata_skill),
        ("Build & Tooling", "Vite, Webpack, Chrome DevTools, Web Vitals, Docker, Git/GitHub, GitHub Actions, Postman")
    ],
    "experience": [
        {
            "role": "Frontend Software Developer",
            "company": "Web Platforms & Client Projects",
            "period": "2024 – Present, Coimbatore",
            "bullets": [
                "Built responsive web platforms (EV_Share geolocation dashboard & Shahihennaholic storefront) with mobile-first UI and LocalStorage sync.",
                "Developed modular UI extensions (FLARUM1) hooking into single-page application router transitions and Mithril.js component mounts.",
                "Integrated Databricks Genie conversational analytics widgets and fast Go (Golang) API endpoints into clean web dashboards."
            ]
        },
        {
            "role": "Systems & Automation Engineer",
            "company": "Independent Systems Lab",
            "period": "2025 – Present, Coimbatore",
            "bullets": [
                "Containerized frontend applications using Docker with automated CI/CD deployment pipelines on AWS.",
                "Built automated data pipelines with PySpark DataFrames and SQL APIs powering downstream visualization workflows."
            ]
        }
    ],
    "projects": [
        {
            "name": "EV_Share Charging Map UI & Shahihennaholic Storefront",
            "badge": "github.com/DHAYALANKANIAPPAN/EV_Share",
            "link": "https://github.com/DHAYALANKANIAPPAN/EV_Share",
            "bullets": [
                "Engineered interactive Leaflet/Mapbox station discovery UI with real-time dock status indicators and responsive cart state with LocalStorage persistence."
            ]
        },
        {
            "name": "FLARUM1 — Modular UI Component Extension",
            "badge": "github.com/DHAYALANKANIAPPAN/FLARUM1",
            "link": "https://github.com/DHAYALANKANIAPPAN/FLARUM1",
            "bullets": [
                "Developed frontend extension extending Flarum community platform with custom UI themes, styling, and Mithril.js lifecycle hooks."
            ]
        },
        databricks_go_project
    ],
    "certs": [
        {"text": "<b>Certificate of Merit: Java + Mongo DB (92% Score)</b> — Hazhtech Career Development Centre / IACT.", "issued": "Issued Sep 2026."},
        {"text": "<b>Techraga Hackathon Winners</b> — KPRCAS.", "issued": "Issued Sep 2026."},
        {"text": "<b>Amazon ECS Knowledge Badge Assessment</b> — Amazon Web Services (AWS), Credly Official Badge.", "issued": "Issued Aug 2026."},
        {"text": "<b>Deploying a CI/CD Pipeline with AWS CDK</b> — AWS Skill Builder Official Lab.", "issued": "Issued Oct 2026."},
        {"text": "<b>Cloud Game Development Knowledge Badge</b> — Amazon Web Services (AWS), Credly Official Badge.", "issued": "Issued Sep 2026."},
        {"text": "<b>Yukthi CTF 2.0 (National CTF)</b> — Tamil Nadu Police & Selfmade Ninja Academy.", "issued": "Issued Sep 2026."}
    ]
}

all_resumes = [
    devops_resume_data,
    full_stack_resume_data,
    mern_resume_data,
    security_resume_data,
    frontend_resume_data
]

for r in all_resumes:
    html_content = render_ats_1page_resume(r)
    html_path = f"resumes_pdf/{r['filename']}.html"
    pdf_path = f"resumes_pdf/{r['filename']}.pdf"
    
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
        
    cmd = [
        "chromium",
        "--headless",
        "--disable-gpu",
        "--no-sandbox",
        "--no-pdf-header-footer",
        "--user-data-dir=./.chromium_tmp",
        f"--print-to-pdf={pdf_path}",
        html_path
    ]
    subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    
    if os.path.exists(pdf_path):
        out = subprocess.check_output(["pdfinfo", pdf_path]).decode()
        page_count = [l.strip() for l in out.splitlines() if "Pages:" in l]
        size_kb = os.path.getsize(pdf_path) / 1024
        print(f"Generated {pdf_path}: {page_count[0]} ({size_kb:.1f} KB)")
    else:
        print(f"Failed to generate {pdf_path}")

shutil.copyfile("resumes_pdf/Dhayalan_K_DevOps_Engineer_Resume.pdf", "resumes_pdf/Dhayalan_K_DevOps_Resume.pdf")
shutil.copyfile("resumes_pdf/Dhayalan_K_DevOps_Engineer_Resume.pdf", "public/resume.pdf")
print("Updated public/resume.pdf with latest 1-page ATS DevOps Engineer resume.")
