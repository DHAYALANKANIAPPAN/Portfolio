import os
import subprocess

os.makedirs("resumes_pdf", exist_ok=True)
os.makedirs(".chromium_tmp", exist_ok=True)

# Cleanly arranged, strictly 1-page ATS-compliant DevOps Engineer resume (Fresher)
# - Simple domain.com link labels (full https:// hrefs)
# - SUMMARY -> EDUCATION (2nd) -> TECHNICAL SKILLS -> PROJECTS -> HANDS-ON LABS & WORKFLOWS -> CERTIFICATIONS -> ACHIEVEMENTS
# - Single-line clean Education rows with right-aligned dates
# - Hands-On Labs & Workflows instead of Experience (accurate for fresher)
# - Clean Anthropic Claude Academy badge listing without "Completed" wording
html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Dhayalan_K_Resume_DevOps_Engineer</title>
<style>
  @page {
    size: letter;
    margin: 0.5in;
  }
  * {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }
  body {
    font-family: Arial, Helvetica, sans-serif;
    color: #000000;
    background: #ffffff;
    font-size: 9.8pt;
    line-height: 1.16;
    -webkit-print-color-adjust: exact;
  }
  .name {
    font-size: 16pt;
    font-weight: bold;
    margin-bottom: 1.5px;
  }
  .contact-line {
    font-size: 9.6pt;
    margin-bottom: 1.5px;
  }
  .links-line {
    font-size: 9.6pt;
    margin-bottom: 4px;
  }
  a {
    color: #003366;
    text-decoration: none;
  }
  .section-heading {
    font-size: 12pt;
    font-weight: bold;
    text-transform: uppercase;
    margin-top: 6px;
    margin-bottom: 2.5px;
  }
  p {
    margin-bottom: 1.5px;
  }
  .entry-block {
    margin-bottom: 4px;
  }
  .entry-block:last-child {
    margin-bottom: 0;
  }
  .row-split {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
  }
  .row-left {
    font-weight: bold;
  }
  .row-edu {
    font-weight: normal;
  }
  .row-right {
    font-style: italic;
    white-space: nowrap;
    margin-left: 10px;
  }
  .bullet {
    padding-left: 13px;
    text-indent: -9px;
    margin-top: 1px;
    margin-bottom: 1px;
  }
  .skill-line {
    margin-bottom: 1.8px;
  }
</style>
</head>
<body>

<div class="name">DHAYALAN K</div>
<div class="contact-line">Coimbatore, Tamil Nadu, India • +91 9385931709 • <a href="mailto:dhaya3486@gmail.com">dhaya3486@gmail.com</a></div>
<div class="links-line">
  <a href="https://github.com/DHAYALANKANIAPPAN">github.com</a> •
  <a href="https://linkedin.com/in/dhaya05">linkedin.com</a> •
  <a href="https://dhayalankaniappan.github.io/Portfolio/">dhayalankaniappan.github.io</a>
</div>

<div class="section-heading">SUMMARY</div>
<p>DevOps Engineer &amp; CSE (Cyber Security) undergraduate (2024–2028) specializing in Infrastructure as Code (IaC), Linux automation, container orchestration, and AI agent workflows. Skilled in Amazon Web Services (AWS), Amazon Elastic Container Service (ECS) Fargate, AWS CDK, CloudFormation, Ansible, and Docker, alongside Apache Spark (PySpark), Databricks, Go (Golang), Model Context Protocol (MCP), Z-Protocol, and Narcox.</p>

<div class="section-heading">EDUCATION</div>
<div class="entry-block">
  <div class="row-split">
    <span class="row-edu"><b>Sri Shakthi Institute of Engineering and Technology</b> — B.E. CSE (Cyber Security), CGPA: 8.21</span>
    <span class="row-right">2024 – 2028</span>
  </div>
</div>
<div class="entry-block">
  <div class="row-split">
    <span class="row-edu"><b>Bharathi Matric Higher Secondary School</b>, Tiruppur — HSE, Grade: 82%</span>
    <span class="row-right">2022 – 2024</span>
  </div>
</div>
<div class="entry-block">
  <div class="row-split">
    <span class="row-edu"><b>RGM Matric Higher Secondary School</b>, Tiruppur — SSLC, Grade: 81%</span>
    <span class="row-right">2018 – 2022</span>
  </div>
</div>

<div class="section-heading">TECHNICAL SKILLS</div>
<div class="skill-line"><b>DevOps, Containers &amp; IaC:</b> Ansible (Playbooks, Roles, Handlers), Docker, Docker Compose, Containerd, Continuous Integration/Continuous Delivery (CI/CD), GitHub Actions, Prometheus, Linux (Ubuntu, Debian, systemd)</div>
<div class="skill-line"><b>Cloud Infrastructure (AWS):</b> Amazon ECS, AWS Fargate, AWS CDK, AWS CloudFormation, Elastic Compute Cloud (EC2), Simple Storage Service (S3), Identity and Access Management (IAM), Virtual Private Cloud (VPC), CloudWatch</div>
<div class="skill-line"><b>Data Engineering &amp; AI Agents:</b> Apache Spark (PySpark), Databricks (Delta Lake, Unity Catalog, Workflows, Genie), Model Context Protocol (MCP), Claude Code, Messages API Tool Use, LLM Evals, Subagents, Agent Skills, AI-Native SDLC</div>
<div class="skill-line"><b>Languages &amp; Security:</b> Go (Golang), Python, Java, C, Rust, Dart, JavaScript, SQL, Bash, HTML5, CSS3, Uncomplicated Firewall (UFW), SSH Hardening, Raw Sockets, TCP/UDP, CRC32, Scapy, Wireshark, Nmap</div>

<div class="section-heading">PROJECTS</div>
<div class="entry-block">
  <div class="row-split">
    <span class="row-left">Ansible Fleet Provisioning &amp; Linux Server Hardening — <a href="https://github.com/DHAYALANKANIAPPAN/Ansible">github.com</a></span>
    <span class="row-right">Jan 2025 – Dec 2026</span>
  </div>
  <div class="bullet">• Built modular Ansible playbooks with role-based variable isolation for idempotent multi-node Linux provisioning without configuration drift (Ansible, YAML, Linux, Bash, UFW).</div>
  <div class="bullet">• Automated UFW default-deny firewall policies and disabled root password SSH logins across Ubuntu and Debian hosts.</div>
</div>

<div class="entry-block">
  <div class="row-split">
    <span class="row-left">Z-Protocol Wire Transport Engine — <a href="https://github.com/DHAYALANKANIAPPAN/Z-Protocol">github.com</a></span>
    <span class="row-right">Jun 2026 – Dec 2026</span>
  </div>
  <div class="bullet">• Engineered a Layer-4 binary protocol on raw Python sockets with a 16-byte header, 3-way handshake state machine (SYN, SYN-ACK, ACK), and sequence numbering (Python, Raw Sockets, Binary Framing, CRC32).</div>
  <div class="bullet">• Implemented CRC32 payload checksum verification and length-prefixed framing to detect tampering and preserve wire order.</div>
</div>

<div class="entry-block">
  <div class="row-split">
    <span class="row-left">Narcox Network Vulnerability Auditor — <a href="https://github.com/DHAYALANKANIAPPAN/Narcox">github.com</a></span>
    <span class="row-right">Jan 2026 – Dec 2026</span>
  </div>
  <div class="bullet">• Built an asynchronous multi-threaded network scanner using a 250-thread socket pool for /24 subnet discovery, TCP/UDP banner grabbing, and service fingerprinting (Python, Scapy, Multithreading, Network Security).</div>
  <div class="bullet">• Added heuristic Common Vulnerabilities and Exposures (CVE) correlation with structured JSON risk audit reporting.</div>
</div>

<div class="section-heading">HANDS-ON LABS &amp; WORKFLOWS</div>
<div class="entry-block">
  <div class="row-split">
    <span class="row-left">Cloud Infrastructure, Big Data Pipelines &amp; Go Services</span>
    <span class="row-right">Jan 2026 – Dec 2026</span>
  </div>
  <div class="bullet">• Containerized workloads on AWS ECS Fargate with auto scaling and engineered CI/CD deployment pipelines via AWS CDK and AWS CloudFormation stacks.</div>
  <div class="bullet">• Processed large datasets using PySpark DataFrames &amp; SQL APIs, passing outputs into lightweight Go (Golang) goroutine services for concurrent execution.</div>
  <div class="bullet">• Built cloud data pipelines on Databricks using Delta Lake, Unity Catalog metadata governance, automated jobs/widgets, and Databricks Genie.</div>
</div>

<div class="section-heading">CERTIFICATIONS</div>
<div class="bullet">• <b>AWS Credentials:</b> Amazon ECS Knowledge Badge (Aug 2026), CI/CD Pipeline with AWS CDK Lab (Oct 2026), AWS CloudFormation Automation Lab (Sep 2026), Cloud Game Development Badge (Sep 2026), 10+ AWS Skill Builder ECS Modules (Nov 2026)</div>
<div class="bullet">• <b>Anthropic Claude Academy Badges:</b> Claude 101, Claude Code 101, Claude Code in Action, Claude Platform 101, Claude Cowork, Claude Tag, Model Context Protocol (MCP) Intro &amp; Advanced Topics, Claude Enterprise Rollout, AI Fluency &amp; Capabilities, Tool Use with Messages API, Evals, Human-Agent Teams, Subagents, Agent Skills, AI-Native SDLC Playbook (Dec 2026)</div>

<div class="section-heading">ACHIEVEMENTS</div>
<div class="bullet">• Winner, Techraga Hackathon — KPRCAS (Sep 2026) • Capture the Flag (CTF) Competitor — Yukthi CTF 2.0 (TN Police), 0xTi HackTiVate 24h CTF (REC Chennai), L3m0n CTF (Amrita University) (Sep 2026)</div>

</body>
</html>
"""

html_path = "resumes_pdf/Dhayalan_K_Resume_DevOps_Engineer.html"
pdf_path = "resumes_pdf/Dhayalan_K_Resume_DevOps_Engineer.pdf"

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
    html_path,
]
subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)

info = subprocess.check_output(["pdfinfo", pdf_path]).decode()
for line in info.splitlines():
    if "Pages:" in line or "File size:" in line:
        print(line)
print("=== pdftotext (default) ===")
print(subprocess.check_output(["pdftotext", pdf_path, "-"]).decode())
