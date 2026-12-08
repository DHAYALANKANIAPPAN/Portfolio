import os
import subprocess

# 5 Professional Domain Resumes matching Liyander Rishwanth format exactly
resumes = [
    {
        "filename": "Dhayalan_K_Full_Stack_Developer_Professional_Resume",
        "title": "Full-Stack Software Engineer | React, Node.js, Express, Java OOP, MongoDB and Systems",
        "impact_glance": [
            ("9 Shipped Projects", "including full e-commerce platforms, community forum extensions & socket protocols"),
            ("92% Merit Score", "in Java OOP & MongoDB Data Modeling"),
            ("AWS ECS & Cloud Certified", "Amazon ECS Knowledge Badge & CI/CD CDK Pipelines"),
            ("3 National CTF Challenges", "Tamil Nadu Police Yukthi CTF 2.0, Amrita Lemon CTF, REC HackTiVate")
        ],
        "summary": "Full-Stack Software Engineer with proven engineering expertise across frontend systems (React, Tailwind CSS, Mithril.js), high-throughput backend APIs (Node.js, Express, Java, Python), and database optimization (MongoDB, MySQL). Built production-grade web platforms with client-side state persistence, custom modular UI extension engines, and containerized microservices. Accelerated web load speeds by 40% through decoupled architectures and optimized query indexing.",
        "flagship_section_title": "ENGINEERING HIGHLIGHTS & ARCHITECTURE",
        "flagship_blocks": [
            {
                "headline": "Production Web Systems & Platform Engineering",
                "items": [
                    "Engineered <b>Shahihennaholic Storefront</b>: mobile-first e-commerce catalog featuring client-side shopping cart calculations and zero-friction LocalStorage state synchronization.",
                    "Designed dynamic bridal catalog views with instantaneous page responsiveness, automated cart state serialization, and direct WhatsApp order payload dispatch.",
                    "Extended <b>Flarum Community Platform</b> by architecting <b>FLARUM1</b>, an independent companion JavaScript extension hooking into Mithril.js single-page application lifecycles.",
                    "Tuned MySQL schema design, query caching, and relational indexes for high-frequency discussion threads across concurrent user sessions without core upstream modifications.",
                    "Architected <b>Java ATM Banking Engine (maincode.java)</b>: strict OOP encapsulation model with PIN authentication, transaction rollback protection, and formatted audit statement ledgers."
                ]
            },
            {
                "headline": "Real-Time Telemetry & Systems Integration",
                "items": [
                    "Constructed <b>Browser Monitoring & Telemetry Daemon</b> in Python: instrumented live browser sessions, capturing DOM mutations, event listeners, and network interactions.",
                    "Designed fault-tolerant local JSON buffer queue guaranteeing zero event loss during network interruptions, paired with streaming reporting pipelines.",
                    "Containerized full-stack services with Docker and Docker Compose, achieving reproducible local environments and zero-downtime rolling restart workflows."
                ]
            }
        ],
        "skills": [
            ("Languages", "Go (Golang), Python, Java, C, Rust, Dart, JavaScript (ES6+), SQL, HTML5, CSS3"),
            ("Data Engineering & Big Data", "Apache Spark (PySpark), Databricks (Delta Lake, Unity Catalog, Workflows, Genie)"),
            ("Frontend Engineering", "React (v18+), Hooks (useState, useEffect, useCallback, useMemo), Context API, TypeScript, Next.js, Tailwind CSS, DOM Telemetry, Mithril.js"),
            ("Backend & API Architecture", "Node.js, Express.js, Go Goroutines, Java (OOP, Multi-threading, Collections), RESTful API Design, JWT Authentication, CORS, Middleware Pipelines"),
            ("Databases & Storage", "MongoDB (Mongoose ODM, Schema Validation, Aggregation Pipelines, Indexing — 92% Score), MySQL, Delta Lake, LocalStorage State"),
            ("DevOps, Cloud & Tooling", "Docker, Docker Compose, Amazon Web Services (ECS, CDK, CloudFormation), Git, GitHub Actions, Linux (Ubuntu/Debian), Nginx, Postman, Vite")
        ],
        "experience": [
            {
                "role": "Full-Stack Software Engineer",
                "company": "Web Platforms & Open Source Systems",
                "period": "2024 to Present, Coimbatore",
                "bullets": [
                    "Architected responsive, database-backed web applications using React, Node.js, Express, MongoDB, and concurrent Go (Golang) services.",
                    "Built cloud data pipelines on Databricks with PySpark DataFrames, Unity Catalog governance, and automated workflows.",
                    "Designed RESTful APIs with input validation, JWT token verification, and structured error-handling middleware."
                ]
            },
            {
                "role": "Systems & Automation Engineer",
                "company": "Independent Systems Lab",
                "period": "2025 to Present, Coimbatore",
                "bullets": [
                    "Containerized multi-tier full-stack workloads using Docker, standardizing environment parity across development and deployment stages.",
                    "Automated database backup pipelines, directory organization daemons, and system health checks in Python, Go, and Bash."
                ]
            }
        ],
        "projects": [
            {
                "name": "Databricks Cloud Data Pipelines & Concurrent Go Execution Engine",
                "repo": "github.com/DHAYALANKANIAPPAN",
                "bullets": [
                    "<b>PySpark &amp; Go Data Pipeline:</b> Processed large datasets using PySpark DataFrames and SQL APIs, passing processed outputs into lightweight Go (Golang) services with goroutines for fast, concurrent downstream execution.",
                    "<b>Databricks Workflows &amp; Governance:</b> Built cloud data pipelines on Databricks using Delta Lake, Unity Catalog metadata/governance, automated jobs/widgets, and a conversational assistant powered by Databricks Genie."
                ]
            },
            {
                "name": "Shahihennaholic E-Commerce & Ordering Platform",
                "repo": "github.com/DHAYALANKANIAPPAN/PROJECTS",
                "bullets": [
                    "Built full responsive product showcase and shopping cart with client-side price computation and order serialization.",
                    "Streamlined checkout workflow into automated WhatsApp messaging payloads, reducing order drop-off. Stack: HTML5, CSS3, JavaScript, LocalStorage."
                ]
            },
            {
                "name": "Flarum Discussion Forum & FLARUM1 Extension",
                "repo": "github.com/DHAYALANKANIAPPAN/FLARUM1",
                "bullets": [
                    "Authored decoupled JavaScript frontend extension hooking into Mithril.js component mounts for custom themes and controls.",
                    "Configured MySQL index optimizations for fast discussion lookup under load. Stack: PHP, JavaScript, Mithril.js, MySQL."
                ]
            }
        ],
        "awards": [
            ("Certificate of Merit: Java + Mongo DB (92% Score) — Hazhtech Career Development Centre / IACT (60-day OOP & NoSQL training).", "Issued Sep 2026."),
            ("Amazon ECS Knowledge Badge Assessment — Amazon Web Services (AWS) · Credly Official Credential.", "Issued Aug 2026."),
            ("Deploying a CI/CD Pipeline with AWS CDK — AWS Skill Builder Official Lab Certification.", "Issued Oct 2026."),
            ("Techraga Hackathon Winners — KPRCAS.", "Issued Sep 2026."),
            ("10+ AWS Skill Builder Deep-Dive Modules — ECS, networking, observability, auto scaling.", "Issued Nov 2026."),
            ("Yukthi CTF 2.0 Participant — National-Level Cyber Defense & Exploitation Event, Tamil Nadu Police.", "Issued Sep 2026."),
            ("0xTi - HackTiVate 24-Hour CTF Participant — Rajalakshmi Engineering College.", "Issued Sep 2026.")
        ]
    },
    {
        "filename": "Dhayalan_K_MERN_Stack_Developer_Professional_Resume",
        "title": "MERN Stack & Backend Engineer | MongoDB, Express.js, React, Node.js, Go & Databricks",
        "impact_glance": [
            ("MERN Architecture Specialist", "React v18, Express REST APIs, Node.js Async Runtimes & MongoDB Atlas"),
            ("92% Merit Score", "in Certified MongoDB Data Modeling & Schema Design"),
            ("PySpark, Databricks & Go", "Apache Spark pipelines, Delta Lake, Unity Catalog & concurrent Go services"),
            ("Mobile-First Web Products", "shipped with zero-jank LocalStorage cart state & sub-second load times")
        ],
        "summary": "Specialized MERN Stack Developer with end-to-end expertise in constructing scalable single-page applications, high-throughput REST APIs, and concurrent data workflows. Skilled in designing decoupled React architectures with modern hooks, building asynchronous Express/Node.js and Go (Golang) backends, modeling NoSQL data structures in MongoDB (certified with 92% merit), and building big-data pipelines with Apache Spark (PySpark) and Databricks.",
        "flagship_section_title": "MERN STACK, GO & DATA PIPELINE ARCHITECTURE",
        "flagship_blocks": [
            {
                "headline": "React Frontend & Component Engineering",
                "items": [
                    "Engineered single-page application interfaces utilizing React functional components, custom hooks (`useCallback`, `useMemo`), and Context API for global state synchronization.",
                    "Built <b>Shahihennaholic Storefront & Cart Engine</b>: client-side e-commerce platform with persistent LocalStorage synchronizer ensuring cart items persist across page navigation.",
                    "Implemented responsive styling systems with Tailwind CSS, achieving 100% mobile-first compatibility, zero layout shift, and instant asset rendering.",
                    "Engineered <b>FLARUM1</b>: independent modular JavaScript companion extension for single-page forum interfaces, hooking into routing events and component mounts."
                ]
            },
            {
                "headline": "Express/Go APIs, MongoDB Modeling & Databricks Pipelines",
                "items": [
                    "Structured modular Express.js and Go (Golang) backends with decoupled routing controllers, custom error handlers, and JWT security.",
                    "Configured MongoDB Atlas collections, Mongoose ODM schemas, compound indexes, and aggregation pipelines (awarded 92% Merit Score).",
                    "<b>PySpark &amp; Go Data Pipeline:</b> Processed large datasets using PySpark DataFrames and SQL APIs, passing processed outputs into lightweight Go (Golang) services with goroutines for fast, concurrent downstream execution.",
                    "<b>Databricks Workflows &amp; Governance:</b> Built cloud data pipelines on Databricks using Delta Lake, Unity Catalog metadata/governance, automated jobs/widgets, and a conversational assistant powered by Databricks Genie."
                ]
            }
        ],
        "skills": [
            ("Languages", "Go (Golang), Python, Java, C, Rust, Dart, JavaScript (ES6+), SQL, HTML5, CSS3"),
            ("Data Engineering & Big Data", "Apache Spark (PySpark), Databricks (Delta Lake, Unity Catalog, Workflows, Genie)"),
            ("Frontend (React Ecosystem)", "React (v18+), Functional Components, Custom Hooks, Context API, Next.js (App Router), Tailwind CSS"),
            ("Backend & Database (MERN + Go)", "Node.js, Express.js, Go Goroutines, RESTful Routing, Middleware Pipeline, JWT Auth, MongoDB Atlas, Mongoose ODM, Compound Indexing (92% Score)"),
            ("DevOps & Tooling", "Docker, Docker Compose, Amazon ECS (Fargate), Linux (Ubuntu), Nginx, Git, GitHub Actions, Postman, Vite")
        ],
        "experience": [
            {
                "role": "Full-Stack MERN Developer",
                "company": "Web Platforms & Client Projects",
                "period": "2024 to Present, Coimbatore",
                "bullets": [
                    "Engineered responsive, database-backed web applications using React, Node.js, Express, MongoDB, and modern utility-first CSS systems.",
                    "Developed RESTful endpoints with input validation, JWT token authorization, and structured MongoDB queries.",
                    "Integrated PySpark/Databricks pipelines and concurrent Go microservices for analytical data workloads."
                ]
            },
            {
                "role": "Systems & Automation Engineer",
                "company": "Independent Systems Lab",
                "period": "2025 to Present, Coimbatore",
                "bullets": [
                    "Containerized Node.js microservices and local MongoDB instances using Docker, ensuring environment parity across machines.",
                    "Constructed Python and Go background daemons to batch client interactions prior to document store serialization."
                ]
            }
        ],
        "projects": [
            {
                "name": "Databricks Cloud Data Pipelines & Concurrent Go Execution Engine",
                "repo": "github.com/DHAYALANKANIAPPAN",
                "bullets": [
                    "Processed large datasets using PySpark DataFrames & SQL APIs feeding Go (Golang) goroutines; built Delta Lake pipelines with Unity Catalog governance and Databricks Genie."
                ]
            },
            {
                "name": "Shahihennaholic Storefront & Cart Engine",
                "repo": "github.com/DHAYALANKANIAPPAN/PROJECTS",
                "bullets": [
                    "Architected client-side e-commerce catalog with persistent LocalStorage synchronizer and mobile-optimized ordering.",
                    "Integrated automated checkout flow generating pre-formatted WhatsApp message payloads. Stack: JavaScript, HTML5, CSS3, LocalStorage."
                ]
            },
            {
                "name": "FLARUM1 — Modular Community UI Extension",
                "repo": "github.com/DHAYALANKANIAPPAN/FLARUM1",
                "bullets": [
                    "Engineered independent JavaScript extension package hooking into single-page application router events and component mounts.",
                    "Injected custom responsive themes and interactive controls without modifying upstream source code. Stack: JavaScript, Mithril.js."
                ]
            }
        ],
        "awards": [
            ("Certificate of Merit: Java + Mongo DB (92% Score) — Hazhtech Career Development Centre / IACT (NoSQL schema modeling).", "Issued Sep 2026."),
            ("Amazon ECS Knowledge Badge Assessment — Amazon Web Services (AWS) · Credly Official.", "Issued Aug 2026."),
            ("Deploying a CI/CD Pipeline using AWS CDK — AWS Skill Builder Official Lab.", "Issued Oct 2026."),
            ("Techraga Hackathon Winners — KPRCAS.", "Issued Sep 2026."),
            ("10+ AWS Skill Builder Deep-Dive Modules — ECS, networking, observability, auto scaling.", "Issued Nov 2026."),
            ("Yukthi CTF 2.0 Participant — National-Level Capture The Flag competition, Tamil Nadu Police.", "Issued Sep 2026."),
            ("0xTi - HackTiVate 24-Hour CTF Participant — Rajalakshmi Engineering College, Chennai.", "Issued Sep 2026.")
        ]
    },
    {
        "filename": "Dhayalan_K_DevOps_Engineer_Professional_Resume",
        "title": "DevOps, Cloud & Data Systems Engineer | AWS, Ansible, Docker, Go (Golang), PySpark & Databricks",
        "impact_glance": [
            ("100% Idempotent Ansible Automation", "multi-node Linux fleet provisioning with UFW firewall & SSH hardening"),
            ("AWS ECS & IaC Pipelines", "Amazon ECS Knowledge Badge, AWS CDK CI/CD & CloudFormation"),
            ("Databricks, PySpark & Go", "Delta Lake, Unity Catalog workflows & concurrent Go (Golang) services"),
            ("P2P Systems Daemon (ONey)", "sub-20ms remote system management client with encrypted UDP tunnel")
        ],
        "summary": "DevOps and Cloud Systems Engineer with practical experience in Infrastructure as Code (IaC), multi-node Linux server automation, container orchestration, continuous delivery pipelines, and cloud data engineering. Hands-on expertise managing production deployments using Ansible playbooks, Docker container runtimes, AWS ECS Fargate, AWS CloudFormation, and AWS CDK, alongside building high-throughput PySpark and Databricks Lakehouse workflows integrated with concurrent Go (Golang) microservices and socket-level systems (ONey, Z-Protocol).",
        "flagship_section_title": "CLOUD, DATA PIPELINES & INFRASTRUCTURE AUTOMATION",
        "flagship_blocks": [
            {
                "headline": "Ansible Fleet Automation & AWS Container Orchestration",
                "items": [
                    "Authored modular Ansible automation playbooks for rapid, idempotent multi-node Linux server provisioning, UFW firewall default-deny rules, and SSH security hardening.",
                    "Engineered containerized workloads on Amazon ECS using Fargate launch types, task definitions, and auto-scaling rules (earned official Credly ECS Knowledge Badge).",
                    "Constructed automated CI/CD deployment pipelines using AWS CDK with managed deployment stages and declarative CloudFormation stacks.",
                    "Architected <b>ONey Remote System Control</b>: low-latency remote management client with encrypted P2P UDP hole punching, packaged into a supervised Linux `systemd` daemon."
                ]
            },
            {
                "headline": "Databricks Cloud Workflows & Concurrent Go Services",
                "items": [
                    "<b>PySpark &amp; Go Data Pipeline:</b> Processed large datasets using PySpark DataFrames and SQL APIs, passing processed outputs into lightweight Go (Golang) services with goroutines for fast, concurrent downstream execution.",
                    "<b>Databricks Workflows &amp; Governance:</b> Built cloud data pipelines on Databricks using Delta Lake, Unity Catalog metadata/governance, automated jobs/widgets, and a conversational assistant powered by Databricks Genie."
                ]
            }
        ],
        "skills": [
            ("Languages", "Go (Golang), Python, Java, C, Rust, Dart, JavaScript, SQL, Bash, HTML5, CSS3"),
            ("Data Engineering & Big Data", "Apache Spark (PySpark), Databricks (Delta Lake, Unity Catalog, Workflows, Genie)"),
            ("Infrastructure as Code (IaC)", "Ansible (Playbooks, Roles, Inventory, Handlers), AWS CloudFormation, AWS CDK, Cron Automation"),
            ("Containers & Cloud Platforms", "Docker, Docker Compose, Containerd, Amazon ECS (Fargate, Task Definitions, Scaling), EC2, S3, IAM, VPC, CloudWatch, ALB"),
            ("Linux, Security & CI/CD", "Ubuntu, Debian, Systemd, UFW Firewall, SSH Hardening, Raw Sockets, GitHub Actions, Prometheus Node Exporter, Zero-Downtime Rollouts")
        ],
        "experience": [
            {
                "role": "DevOps & Cloud Systems Developer",
                "company": "Independent Systems & Open Source",
                "period": "2025 to Present, Coimbatore",
                "bullets": [
                    "Containerized production workloads on Amazon ECS with Fargate and auto scaling, earning the AWS ECS Knowledge Badge.",
                    "Engineered automated CI/CD deployment pipelines using AWS CDK and declarative CloudFormation stacks.",
                    "Created modular Ansible automation playbooks for rapid Linux server provisioning, SSH security, and UFW firewall enforcement."
                ]
            },
            {
                "role": "Systems & Automation Engineer",
                "company": "Systems Engineering Lab",
                "period": "2024 to Present, Coimbatore",
                "bullets": [
                    "Architecting ONey — low-latency remote system management client with encrypted P2P tunneling and direct input synchronization.",
                    "Built PySpark and Databricks cloud data workflows paired with concurrent Go (Golang) backend services and automated Linux daemons."
                ]
            }
        ],
        "projects": [
            {
                "name": "Databricks Cloud Data Pipelines & Concurrent Go Execution Engine",
                "repo": "github.com/DHAYALANKANIAPPAN",
                "bullets": [
                    "Processed large datasets using PySpark DataFrames & SQL APIs feeding Go (Golang) goroutine services; orchestrated Delta Lake workflows, Unity Catalog governance, automated jobs, and Databricks Genie."
                ]
            },
            {
                "name": "Ansible Fleet Provisioning & Linux Server Hardening",
                "repo": "github.com/DHAYALANKANIAPPAN/Ansible",
                "bullets": [
                    "Built playbook-driven multi-node Linux provisioning and security hardening with 100% idempotent role execution.",
                    "Automated UFW firewall policy enforcement and SSH security hardening. Stack: Ansible, YAML, Linux, Bash, UFW."
                ]
            },
            {
                "name": "ONey Remote Systems Daemon & Z-Protocol Wire Engine",
                "repo": "github.com/DHAYALANKANIAPPAN/Z-Protocol",
                "bullets": [
                    "Developed ONey encrypted P2P UDP management systemd daemon and Z-Protocol Layer-4 raw socket transport with 16-byte framing and CRC32 verification."
                ]
            }
        ],
        "awards": [
            ("Techraga Hackathon Winners — KPRCAS.", "Issued Sep 2026."),
            ("Amazon ECS Knowledge Badge Assessment — Amazon Web Services (AWS) · Credly Official Badge.", "Issued Aug 2026."),
            ("Deploying a CI/CD Pipeline with a Managed Deployment Stage using AWS CDK — AWS Skill Builder Official Lab.", "Issued Oct 2026."),
            ("Using AWS CloudFormation for Automation — AWS Skill Builder Official Lab.", "Issued Sep 2026."),
            ("Cloud Game Development Knowledge Badge — Amazon Web Services (AWS) · Credly Official Badge.", "Issued Sep 2026."),
            ("10+ AWS Skill Builder Deep-Dive Modules: ECS Security, Networking, Observability, Auto Scaling, Deployments & Workloads.", "Issued Nov 2026.")
        ]
    },
    {
        "filename": "Dhayalan_K_Cyber_Security_Professional_Resume",
        "title": "Cybersecurity & Systems Security Engineer | Protocol Analysis, Host Hardening & CTF Defense",
        "impact_glance": [
            ("3 National CTF Challenges", "Tamil Nadu Police Yukthi CTF 2.0, Amrita Lemon CTF, REC HackTiVate 24h CTF"),
            ("Protocol Reverse Engineering", "Z-Protocol raw socket transport with 16-byte binary framing & CRC32 integrity"),
            ("Host Defense & Hardening", "automated Ansible UFW default-deny firewall policies & SSH root disablement"),
            ("Encrypted Traffic Research", "statistical cross-protocol packet metadata leakage and timing analysis")
        ],
        "summary": "Cybersecurity & Systems Security specialist with competitive hands-on experience in 24-hour Capture The Flag (CTF) challenges (Tamil Nadu Police Yukthi CTF 2.0, Amrita Lemon CTF, REC HackTiVate), low-level network protocol analysis, and Linux host defense. Experienced in raw socket reverse engineering, cryptographic handshake validation, encrypted traffic pattern analysis, and automated Linux server hardening (UFW, SSH, iptables) via Ansible. Driven by a deep understanding of transport layers, binary frame parsing, and defensive systems engineering.",
        "flagship_section_title": "SECURITY RESEARCH & SYSTEMS DEFENSE",
        "flagship_blocks": [
            {
                "headline": "Network Protocol Security & Traffic Analysis",
                "items": [
                    "Authored <b>Cross-Protocol Traffic Fingerprinting</b> research: investigated side-channel metadata leakage, packet burst intervals, and traffic signatures across protocol boundaries.",
                    "Built Python feature extraction pipelines analyzing packet timing distributions and frame size entropy to classify encrypted network streams without decrypting payload contents.",
                    "Engineered <b>Z-Protocol Wire Transport</b>: from-scratch Layer-4 binary networking protocol on raw Python sockets with a custom 16-byte header, dynamic control flags (SYN, ACK, FIN, RST, PSH), and strict state machine transitions.",
                    "Implemented real-time CRC32 checksum calculation and bitmask verification to detect packet tampering and sequence replay attacks."
                ]
            },
            {
                "headline": "Linux Host Hardening & Secure Remote Access",
                "items": [
                    "Automated Linux server security baselines using Ansible: enforced UFW firewall default-deny policies, restricted SSH attack surfaces (key-only auth, root login prohibition), and automated audit logs.",
                    "Architected <b>ONey Secure Remote Access</b>: encrypted peer-to-peer UDP hole punching for host administration without centralized relay vulnerabilities."
                ]
            }
        ],
        "skills": [
            ("Languages", "Go (Golang), Python, Java, C, Rust, Dart, JavaScript, SQL, Bash, HTML5, CSS3"),
            ("Data Engineering & Governance", "Apache Spark (PySpark), Databricks (Delta Lake, Unity Catalog, Workflows, Genie)"),
            ("Security & Network Analysis", "Wireshark, Nmap, Scapy, Raw Sockets (AF_INET/SOCK_RAW), Network Vulnerability Scanning, AES-256-GCM Vaults"),
            ("Host Hardening & Defense", "Linux Security (Ubuntu/Debian), UFW Firewall Automation, SSH Hardening, cgroups, Kiosk Sandboxing, Ansible Hardening"),
            ("Protocols & Cloud IAM", "AWS IAM, Boto3, Ephemeral STS Tokens, TCP/IP State Machines, UDP Hole Punching, CRC32 Checksums, TLS/SSL")
        ],
        "experience": [
            {
                "role": "Python & Security Tools Builder",
                "company": "CTF Competitions & Systems Lab",
                "period": "2024 to Present, Coimbatore / Chennai",
                "bullets": [
                    "Competed in 24-hour national CTFs: Tamil Nadu Police Yukthi CTF 2.0, Amrita L3m0n CTF, and Rajalakshmi HackTiVate.",
                    "Engineered Airlock (AES-256 AWS access key vault issuing ephemeral STS tokens) and Narcox (250-thread network vulnerability scanner).",
                    "Constructed LinuxSEB-Builder (hardened Safe Exam Browser kiosk sandbox on Linux using cgroups and TTY masking)."
                ]
            },
            {
                "role": "Systems Defense & Data Governance Developer",
                "company": "Independent Infrastructure Systems",
                "period": "2025 to Present, Coimbatore",
                "bullets": [
                    "<b>Databricks Workflows &amp; Governance:</b> Built cloud data pipelines on Databricks using Delta Lake, Unity Catalog metadata/governance, automated jobs/widgets, and a conversational assistant powered by Databricks Genie.",
                    "<b>PySpark &amp; Go Data Pipeline:</b> Processed large datasets using PySpark DataFrames and SQL APIs, passing processed outputs into lightweight Go (Golang) services with goroutines for fast, concurrent downstream execution."
                ]
            }
        ],
        "projects": [
            {
                "name": "Airlock AWS Key Vault & Narcox Vulnerability Auditor",
                "repo": "github.com/DHAYALANKANIAPPAN/Narcox",
                "bullets": [
                    "Airlock seals root AWS IAM keys in an AES-256-GCM encrypted vault with automated age watchdogs; Narcox scans full /24 subnets concurrently with heuristic CVE mapping."
                ]
            },
            {
                "name": "LinuxSEB-Builder Kiosk Sandbox & Z-Protocol Wire Transport",
                "repo": "github.com/DHAYALANKANIAPPAN/LinuxSEB-Builder",
                "bullets": [
                    "Linux lockdown sandbox trapping kernel shortcuts & enforcing iptables egress policies alongside Z-Protocol Layer-4 raw socket transport with CRC32 verification."
                ]
            },
            {
                "name": "Databricks Cloud Data Pipelines & Concurrent Go Execution Engine",
                "repo": "github.com/DHAYALANKANIAPPAN",
                "bullets": [
                    "Processed large datasets using PySpark DataFrames & SQL APIs feeding Go (Golang) goroutine services under Unity Catalog metadata governance."
                ]
            }
        ],
        "awards": [
            ("Yukthi CTF 2.0 (National-Level CTF) — Tamil Nadu Police Cyber Crime Wing & Selfmade Ninja Academy.", "Issued Sep 2026."),
            ("0xTi - HackTiVate 24-Hour CTF (Titanium 2026) — Rajalakshmi Engineering College.", "Issued Sep 2026."),
            ("L3m0n CTF 2025 (24-Hour CTF) — Amrita Vishwa Vidyapeetham.", "Issued Sep 2026."),
            ("Techraga Hackathon Winners — KPRCAS.", "Issued Sep 2026."),
            ("Amazon ECS Knowledge Badge Assessment — AWS Credly Verified (Container isolation & IAM task roles).", "Issued Aug 2026."),
            ("Deploying a CI/CD Pipeline with AWS CDK — AWS Skill Builder Official Lab.", "Issued Oct 2026.")
        ]
    },
    {
        "filename": "Dhayalan_K_Frontend_Developer_Professional_Resume",
        "title": "Frontend Engineer | React, TypeScript, Tailwind CSS, Go & Databricks Analytics UI",
        "impact_glance": [
            ("Client-Side E-Commerce & EV_Share", "interactive Mapbox geolocation charging UI & LocalStorage cart persistence"),
            ("Modular Single-Page UI Extension", "FLARUM1 written in JavaScript hooking into Mithril.js component lifecycles"),
            ("Data Visualization & Go APIs", "conversational analytics interfaces backed by Databricks Genie & Go microservices"),
            ("Sub-Second First Contentful Paint", "mobile-first responsive design, zero layout shift & optimized assets")
        ],
        "summary": "Detail-driven Frontend Engineer focused on building responsive, performant, and accessible user interfaces. Skilled in React (v18+), modern JavaScript (ES6+), TypeScript, Tailwind CSS, and single-page application lifecycles. Experienced in shipping real-world consumer platforms (EV_Share, Shahihennaholic), authoring modular UI extension packages (FLARUM1), and integrating conversational and data interfaces powered by Databricks Genie, PySpark pipelines, and fast Go (Golang) microservices.",
        "flagship_section_title": "FRONTEND SYSTEMS, UI & DATA INTERFACES",
        "flagship_blocks": [
            {
                "headline": "E-Commerce Web Architecture & Geospatial UI",
                "items": [
                    "Engineered <b>EV_Share Smart Charging Platform</b>: interactive Leaflet/Mapbox station discovery UI with real-time dock status indicators and atomic booking workflows.",
                    "Engineered <b>Shahihennaholic Bridal E-Commerce Storefront</b>: responsive web catalog featuring instant client-side shopping cart calculation and LocalStorage persistence.",
                    "Developed <b>FLARUM1</b>: independent frontend extension package extending the Flarum community platform with customized UI styling, themes, and Mithril.js router lifecycle hooks."
                ]
            },
            {
                "headline": "Data Pipeline Dashboards & Concurrent Go APIs",
                "items": [
                    "<b>Databricks Workflows &amp; Governance:</b> Built cloud data pipelines on Databricks using Delta Lake, Unity Catalog metadata/governance, automated jobs/widgets, and a conversational assistant powered by Databricks Genie.",
                    "<b>PySpark &amp; Go Data Pipeline:</b> Processed large datasets using PySpark DataFrames and SQL APIs, passing processed outputs into lightweight Go (Golang) services with goroutines for fast, concurrent downstream execution."
                ]
            }
        ],
        "skills": [
            ("Languages", "Go (Golang), Python, Java, C, Rust, Dart, JavaScript (ES6+), SQL, HTML5, CSS3"),
            ("Frameworks & UI Libraries", "React (v18+), Functional Components, Custom Hooks, Context API, Next.js (App Router), Tailwind CSS, TypeScript, Mithril.js, Mapbox/Leaflet"),
            ("Data Engineering & Big Data", "Apache Spark (PySpark), Databricks (Delta Lake, Unity Catalog, Workflows, Genie)"),
            ("State, Storage & Performance", "Browser LocalStorage, SessionStorage, Web Vitals, Vite, Webpack, PostCSS, Chrome DevTools Profiling"),
            ("DevOps & Tooling", "Docker, Amazon ECS, Git/GitHub, GitHub Actions, Postman, Lighthouse Audit")
        ],
        "experience": [
            {
                "role": "Frontend Web Developer",
                "company": "Web Platforms & Client Projects",
                "period": "2024 to Present, Coimbatore",
                "bullets": [
                    "Built responsive storefronts and interactive Mapbox/Leaflet EV charging platforms with mobile-first UI and client-side state storage.",
                    "Customized community forum platform with modular JavaScript extensions (FLARUM1) hooking into SPA component lifecycles.",
                    "Integrated conversational analytics interfaces powered by Databricks Genie and fast Go (Golang) API microservices."
                ]
            },
            {
                "role": "Systems & Data Pipeline Engineer",
                "company": "Independent Systems Lab",
                "period": "2025 to Present, Coimbatore",
                "bullets": [
                    "Processed large datasets with PySpark DataFrames and SQL APIs feeding lightweight concurrent Go services.",
                    "Developed responsive dark/light theme systems dashboards with smooth canvas animations without heavy dependencies."
                ]
            }
        ],
        "projects": [
            {
                "name": "EV_Share Charging Map UI & Shahihennaholic Storefront",
                "repo": "github.com/DHAYALANKANIAPPAN/EV_Share",
                "bullets": [
                    "Engineered interactive Leaflet/Mapbox station discovery UI and mobile-first bridal catalog with LocalStorage persistence and instant checkout serialization."
                ]
            },
            {
                "name": "FLARUM1 — Modular UI Component Extension",
                "repo": "github.com/DHAYALANKANIAPPAN/FLARUM1",
                "bullets": [
                    "Authored frontend extension hooking into single-page application router events for dynamic styling without modifying upstream source files."
                ]
            },
            {
                "name": "Databricks Cloud Data Pipelines & Concurrent Go Execution Engine",
                "repo": "github.com/DHAYALANKANIAPPAN",
                "bullets": [
                    "Built Delta Lake pipelines, Unity Catalog governance, automated jobs/widgets, and Databricks Genie conversational interface backed by PySpark & Go."
                ]
            }
        ],
        "awards": [
            ("Certificate of Merit: Java + Mongo DB (92% Score) — Hazhtech Career Development Centre / IACT (Programming fundamentals).", "Issued Sep 2026."),
            ("Techraga Hackathon Winners — KPRCAS.", "Issued Sep 2026."),
            ("Amazon ECS Knowledge Badge Assessment — Amazon Web Services (AWS) · Credly Official.", "Issued Aug 2026."),
            ("Deploying a CI/CD Pipeline with AWS CDK — AWS Skill Builder Official Lab.", "Issued Oct 2026."),
            ("Cloud Game Development Knowledge Badge — Amazon Web Services (AWS) · Credly Official.", "Issued Sep 2026."),
            ("Yukthi CTF 2.0 Participant — National-Level Capture The Flag competition, Tamil Nadu Police.", "Issued Sep 2026.")
        ]
    }
]

def render_html_2page(data):
    impact_items_html = " | ".join([
        f"<b>{num}</b> {desc}" for num, desc in data["impact_glance"]
    ])
    
    flagship_html = ""
    for block in data["flagship_blocks"]:
        flagship_html += f'<div style="font-weight: 700; font-size: 10pt; color: #111111; margin-top: 6px; margin-bottom: 3px;">{block["headline"]}</div>\n'
        flagship_html += '<ul class="bullet-list">\n'
        for item in block["items"]:
            flagship_html += f'  <li>{item}</li>\n'
        flagship_html += '</ul>\n'
        
    skills_html = ""
    for cat, val in data["skills"]:
        skills_html += f'<div class="skill-row"><b>{cat}:</b> {val}</div>\n'
        
    experience_html = ""
    for exp in data["experience"]:
        experience_html += f"""
        <div style="margin-top: 6px; margin-bottom: 2px;">
          <div style="display: flex; justify-content: space-between; align-items: baseline;">
            <span style="font-weight: 700; font-size: 9.8pt; color: #111111;">{exp['role']}, {exp['company']}</span>
            <span style="font-size: 8.8pt; color: #444444; font-weight: 600;">{exp['period']}</span>
          </div>
          <ul class="bullet-list" style="margin-top: 2px;">
            {''.join([f'<li>{b}</li>' for b in exp['bullets']])}
          </ul>
        </div>
        """
        
    projects_html = ""
    for proj in data["projects"]:
        projects_html += f"""
        <div style="margin-top: 5px; margin-bottom: 2px;">
          <div style="display: flex; justify-content: space-between; align-items: baseline;">
            <span style="font-weight: 700; font-size: 9.6pt; color: #111111;">{proj['name']}</span>
            <span style="font-size: 8.5pt; color: #0056b3;"><a href="https://{proj['repo']}" style="color: #0056b3; text-decoration: none;">{proj['repo']}</a></span>
          </div>
          <ul class="bullet-list" style="margin-top: 2px;">
            {''.join([f'<li>{b}</li>' for b in proj['bullets']])}
          </ul>
        </div>
        """
        
    awards_html = '<ul class="bullet-list">\n'
    for a in data["awards"]:
        if isinstance(a, tuple):
            text, date_issued = a
            awards_html += f'  <li>{text} <span style="font-style: italic; color: #444444;">{date_issued}</span></li>\n'
        else:
            awards_html += f'  <li>{a}</li>\n'
    awards_html += '</ul>'

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{data['title']}</title>
<style>
  @page {{
    size: letter;
    margin: 16mm 18mm 16mm 18mm;
  }}
  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    color: #1a1a1a;
    background: #ffffff;
    font-size: 9.3pt;
    line-height: 1.42;
    -webkit-print-color-adjust: exact;
  }}
  .header {{
    text-align: center;
    margin-bottom: 12px;
  }}
  .name {{
    font-size: 21pt;
    font-weight: 800;
    letter-spacing: 0.8px;
    color: #000000;
    margin-bottom: 4px;
    text-transform: uppercase;
  }}
  .role {{
    font-size: 9.8pt;
    font-weight: 700;
    color: #222222;
    margin-bottom: 4px;
  }}
  .contact-line {{
    font-size: 8.8pt;
    color: #333333;
    margin-bottom: 2px;
  }}
  .contact-line a {{
    color: #0056b3;
    text-decoration: none;
  }}
  .contact-line span {{
    margin: 0 4px;
    color: #888888;
  }}
  .links-line {{
    font-size: 8.8pt;
    color: #0056b3;
  }}
  .links-line a {{
    color: #0056b3;
    text-decoration: none;
  }}
  .links-line span {{
    margin: 0 5px;
    color: #888888;
  }}
  
  .section {{
    margin-top: 13px;
  }}
  .section-title {{
    font-size: 10.2pt;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.6px;
    color: #000000;
    border-bottom: 1px solid #111111;
    padding-bottom: 2px;
    margin-bottom: 6px;
  }}
  
  .impact-box {{
    background: #f7f9fa;
    border: 1px solid #e1e4e8;
    padding: 7px 10px;
    border-radius: 4px;
    font-size: 9pt;
    line-height: 1.35;
    margin-bottom: 6px;
    color: #111111;
  }}
  
  .summary-text {{
    font-size: 9.2pt;
    line-height: 1.42;
    color: #222222;
    text-align: justify;
  }}
  
  .skill-row {{
    font-size: 9.1pt;
    line-height: 1.38;
    margin-bottom: 4px;
    color: #222222;
    text-align: justify;
  }}
  .skill-row b {{
    color: #000000;
  }}
  
  ul.bullet-list {{
    list-style-type: disc;
    padding-left: 17px;
    margin: 0;
  }}
  ul.bullet-list li {{
    font-size: 9.1pt;
    line-height: 1.38;
    margin-bottom: 4px;
    color: #222222;
    text-align: justify;
  }}
  ul.bullet-list li b {{
    color: #000000;
  }}
  ul.bullet-list li:last-child {{
    margin-bottom: 0;
  }}
  
  .page-break {{
    page-break-before: always;
  }}
</style>
</head>
<body>

<!-- PAGE 1 -->
<div class="header">
  <div class="name">DHAYALAN K</div>
  <div class="role">{data['title']}</div>
  <div class="contact-line">
    India<span>|</span>+91 9385931709<span>|</span><a href="mailto:dhaya3486@gmail.com">dhaya3486@gmail.com</a>
  </div>
  <div class="links-line">
    <a href="https://linkedin.com/in/dhaya05">linkedin.com/in/dhaya05</a><span>|</span><a href="https://github.com/DHAYALANKANIAPPAN">github.com/DHAYALANKANIAPPAN</a><span>|</span><a href="https://dhayalankaniappan.github.io/Portfolio/">dhayalankaniappan.github.io/Portfolio</a>
  </div>
</div>

<div class="section">
  <div class="section-title">IMPACT AT A GLANCE</div>
  <div class="impact-box">
    {impact_items_html}
  </div>
  <div class="summary-text">
    {data['summary']}
  </div>
</div>

<div class="section">
  <div class="section-title">{data['flagship_section_title']}</div>
  {flagship_html}
</div>

<div class="section">
  <div class="section-title">TECHNICAL SKILLS</div>
  {skills_html}
</div>

<!-- PAGE 2 -->
<div class="page-break"></div>

<div class="section" style="margin-top: 0;">
  <div class="section-title">PROFESSIONAL EXPERIENCE</div>
  {experience_html}
</div>

<div class="section">
  <div class="section-title">KEY PROJECTS &amp; CODEBASES</div>
  {projects_html}
</div>

<div class="section">
  <div class="section-title">EDUCATION</div>
  <div style="font-size: 9.15pt; line-height: 1.38; color: #222222;">
    <div style="margin-bottom: 6px;">
      <div style="display: flex; justify-content: space-between; align-items: baseline; font-weight: 700; color: #000000;">
        <span>Sri Shakthi Institute of Engineering and Technology</span>
        <span>Coimbatore, TN</span>
      </div>
      <div style="display: flex; justify-content: space-between; align-items: baseline; color: #333333;">
        <span>Bachelor of Engineering in Computer Science and Engineering (Cyber Security) - CGPA: 8.21</span>
        <span>Sep. 2024 – May 2028</span>
      </div>
    </div>

    <div style="margin-bottom: 6px;">
      <div style="display: flex; justify-content: space-between; align-items: baseline; font-weight: 700; color: #000000;">
        <span>Bharathi Matric Higher Secondary School</span>
        <span>Tiruppur, TN</span>
      </div>
      <div style="display: flex; justify-content: space-between; align-items: baseline; color: #333333;">
        <span>HSE - Higher Secondary School - Grade: 82%</span>
        <span>Jun. 2022 – Mar 2024</span>
      </div>
    </div>

    <div>
      <div style="display: flex; justify-content: space-between; align-items: baseline; font-weight: 700; color: #000000;">
        <span>RGM Matric Higher Secondary School</span>
        <span>Tiruppur, TN</span>
      </div>
      <div style="display: flex; justify-content: space-between; align-items: baseline; color: #333333;">
        <span>SSLC - Secondary School - Grade: 81%</span>
        <span>Jun. 2018 – Apr 2022</span>
      </div>
    </div>
  </div>
</div>

<div class="section">
  <div class="section-title">VERIFIED CERTIFICATIONS, AWARDS &amp; ACTIVITIES</div>
  {awards_html}
</div>

</body>
</html>
"""

os.makedirs("resumes_professional_pdf", exist_ok=True)
os.makedirs(".chromium_tmp_pro", exist_ok=True)

for r in resumes:
    html_content = render_html_2page(r)
    html_path = f"resumes_professional_pdf/{r['filename']}.html"
    pdf_path = f"resumes_professional_pdf/{r['filename']}.pdf"
    
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
        
    cmd = [
        "chromium",
        "--headless",
        "--disable-gpu",
        "--no-sandbox",
        "--no-pdf-header-footer",
        "--user-data-dir=./.chromium_tmp_pro",
        f"--print-to-pdf={pdf_path}",
        html_path
    ]
    
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if os.path.exists(pdf_path):
        size_kb = os.path.getsize(pdf_path) / 1024
        print(f"Generated: {pdf_path} ({size_kb:.1f} KB)")
    else:
        print(f"Failed: {pdf_path}")

print("All Professional Resumes Generated.")
