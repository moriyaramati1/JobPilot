Moriya Ramati
Full-Stack Software Engineer

PROFILE
Software Engineer specializing in distributed systems and cloud platforms. Experienced in building scalable backend and frontend services with Python/Flask and Angular/TypeScript, with expertise in authorization systems, performance optimization, asynchronous processing, and cloud-native deployment.
PROFESSIONAL EXPERIENCE
IDF October 2023 – Present

Full-Stack Software Engineer
- Developed and maintained a distributed cloud self-service platform using Python and Angular/TypeScript, owning end-to-end features across backend, APIs, databases, and UI.
- As part of a 3-engineer team, designed and implemented a centralized authorization architecture using SpiceDB, replacing service-specific permission logic across 10+ services with a unified access-control model.
- Built a Redis-backed materialization layer over SpiceDB (source of truth), where all permissions are written to Redis asynchronously, reducing authorized-resource lookups from ~10s to ~5ms.
- Contributed to the architectural research addressing the dual-write problem between distributed systems, designing an Outbox-based consistency mechanism between SQL Server and SpiceDB — packaged as a reusable internal SDK.
- Implemented real-time permission-update notifications via WebSockets (Socket.IO), informing users the moment their access changed.
- Developed a full-stack resource-management feature as part of a transition from project-level to deployment-level resource allocation, adding debt tracking for over-allocated deployments and resource reallocation from parent entities.
- Optimized a critical page (SQL query tuning, pagination, on-demand loading), cutting load time from ~35s to ~0.5s.
- Built asynchronous processing with Celery/Redis and deployed production services on OpenShift using Helm and GitLab CI.
- Maintained comprehensive test coverage using PyTest and Cypress across unit, integration, and E2E tests.
  ODMachine
  July 2022 – January 2023 · Herzliya Pituach

Data Engineer
- Developed ETL processes to improve data consistency across multiple datasets and unify data workflows.
- Designed and developed REST APIs using Python/Flask, integrating PostgreSQL and Neo4j for data management, with data validation and comprehensive testing.
- Contributed to CI/CD automation with GitHub Actions to improve testing and deployment reliability.
  Faculty of Medicine, HUJI
  October – December 2021

Data Analyst
- Analyzed gene-expression data of prostate cancer patients using Python, Pandas, and NumPy; applied SVD for dimensionality reduction and developed data visualizations.
  SKILLS
- Languages & Frameworks: Python, TypeScript, Flask, Angular, RxJS
- Backend & Architecture: Microservices, Distributed Systems, REST APIs, SpiceDB, Celery
- Databases & Caching: SQL Server, PostgreSQL, Elasticsearch, Redis, Neo4j
- Cloud-Native & DevOps: Docker, Kubernetes, OpenShift, Helm, GitLab CI, GitHub Actions
- Testing & Observability: PyTest, unittest, Cypress, Grafana, Prometheus
- Other: Git, Linux, Socket.IO
  EDUCATION
  Honors B.Sc. in Bioinformatics
  October 2019 – July 2021

Lev Academic Center, Jerusalem

GPA: 94/100 · Dean's List