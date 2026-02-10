Build **DataStack** - a self-service analytics platform on Kubernetes that data teams actually use.

## The Stack
Deploy these components on Kubernetes:
1. **PostgreSQL** - Analytics database
2. **Apache Airflow** - ETL orchestration
3. **Metabase** - BI/dashboarding tool
4. **MinIO** - Object storage (data lake)
5. **Prometheus + Grafana** - Monitoring

## Requirements

### Must Have:
- All components running on K8s (no Docker Compose, no local processes)
- Persistent data (database survives pod restarts)
- Service discovery (components find each other via K8s Services)
- Proper resource management (CPU/memory limits)
- Health checks (liveness/readiness probes)
- At least one working ETL pipeline (MinIO → Airflow → Postgres → Metabase)
- High availability for critical components (multiple replicas)
- Monitoring stack showing resource usage and pipeline status

### Nice to Have (Bonus):
- Secrets management (not hardcoded passwords)
- Ingress for external access
- Horizontal Pod Autoscaling for Airflow workers
- Backup/restore strategy for Postgres
- CI/CD for deploying new DAGs

## Constraints
- Zero copy-paste from tutorials - you build from research
- You make all architectural decisions
- You debug your own problems
- Document everything (architecture diagrams, decisions, trade-offs)

## Architectural Decisions You Must Make

For each component, decide and justify:

### PostgreSQL:
- Deployment or StatefulSet? Why?
- How many replicas? Why?
- What storage class? How much storage?
- How do other services discover it?
- How do you handle backups?

### Airflow:
- Which executor? (LocalExecutor, CeleryExecutor, KubernetesExecutor)
- How many schedulers? Why?
- How many webservers?
- Where does metadata go? (Postgres? SQLite?)
- How do DAGs get deployed?

### Metabase:
- Deployment or StatefulSet? Why?
- How many replicas?
- Where does it store metadata?
- How do users access it?

### MinIO:
- Deployment or StatefulSet? Why?
- Single tenant or distributed?
- How much storage?

### Monitoring:
- What metrics matter for a data platform?
- How do you alert on failures?

## Learning Objectives

By building this, you'll master:

**Day 4 Kubernetes Concepts:**
- Deployments vs StatefulSets (which for what component?)
- ReplicaSets (how many replicas for each service?)
- Rolling updates (how to update Airflow without downtime?)
- Scaling (when does Airflow need more workers?)
- Self-healing (what happens when Postgres crashes?)

**Platform Engineering:**
- Service mesh basics
- Data persistence strategies
- High availability patterns
- Resource optimization
- Production troubleshooting

## Suggested Phases

### Phase 1: Core Infrastructure
- Namespace setup
- Storage classes and PVCs
- PostgreSQL StatefulSet
- Verify data persists across pod restarts

### Phase 2: Orchestration Layer
- Deploy Airflow (your choice of executor)
- Configure metadata DB connection
- Deploy first DAG
- Verify scheduler + webserver working

### Phase 3: Data Layer
- Deploy MinIO
- Upload sample CSV
- Create Airflow DAG that reads from MinIO, writes to Postgres

### Phase 4: Visualization
- Deploy Metabase
- Connect to Postgres
- Create dashboard from transformed data

### Phase 5: Observability
- Deploy Prometheus + Grafana
- Scrape metrics from all services
- Create dashboards for pipeline monitoring

### Phase 6: Production Hardening
- Add health checks everywhere
- Configure resource limits properly
- Set up PodDisruptionBudgets
- Test failure scenarios

## Deliverables

### 1. Architecture Document (Markdown)
Write a technical design doc covering:
- System architecture diagram
- Component responsibilities
- Service dependencies
- Data flow diagram
- Resource allocation strategy
- High availability design
- Failure scenarios and handling
- Trade-offs you made and why

### 2. Complete K8s Manifests
Organized directory structure:
```
datastack/
├── README.md (setup instructions)
├── architecture.md (your design doc)
├── namespaces/
├── storage/
├── postgresql/
├── airflow/
├── minio/
├── metabase/
├── monitoring/
└── sample-data/
```

### 3. Working Demo
Prove it works with screenshots:
- All services running (`kubectl get all`)
- Airflow UI showing successful DAG run
- Metabase dashboard with real data
- Grafana showing service metrics
- Logs showing ETL pipeline execution

### 4. Failure Testing
Prove resilience by documenting:
- Kill Postgres pod → restarts with data intact
- Kill Airflow scheduler → restarts and resumes scheduling
- Simulate node failure → pods reschedule
- Document each test and result

### 5. Deep Dive Questions

Answer these after building:

**Q1:** Why did you choose Deployment vs StatefulSet for each component? Explain the trade-offs.

**Q2:** Your Airflow scheduler crashes while a DAG is running. What happens to:
- Running tasks?
- Scheduled tasks?
- The task history?

**Q3:** You need to update Airflow from 2.7 to 2.8. Walk me through your update strategy with zero downtime. What could go wrong?

**Q4:** Postgres is running out of disk space. How do you:
- Detect this before it crashes?
- Expand the volume without downtime?
- Prevent it from happening again?

**Q5:** Your company wants to run 100 daily ETL jobs. What becomes the bottleneck? How do you scale:
- Airflow scheduler?
- Airflow workers?
- Postgres?

**Q6:** A data analyst complains Metabase is slow. How do you:
- Diagnose the problem?
- Determine if it's Metabase or Postgres?
- Optimize the system?

**Q7:** You're presenting this platform to leadership. They ask: "What happens if the Kubernetes cluster crashes?" What's your answer?
