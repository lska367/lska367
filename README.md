<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="Kai Yang — Big Data Development Intern at ByteDance; M.S. in AI at ECNU" width="100%">
</picture>

<div align="center">

**✨ Make AI usable everywhere 🌍**

[![Email](https://img.shields.io/badge/email-yangkamboy%40outlook.com-EA4335?style=flat-square&logo=microsoftoutlook&logoColor=white)](mailto:yangkamboy@outlook.com)
[![GitHub](https://img.shields.io/badge/GitHub-lska367-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/lska367)
[![Blog](https://img.shields.io/badge/Blog-lska367.github.io-FF5722?style=flat-square&logo=githubpages&logoColor=white)](https://lska367.github.io)
[![Followers](https://img.shields.io/github/followers/lska367?style=flat-square&logo=github&label=Followers&color=2563EB)](https://github.com/lska367?tab=followers)

</div>

> 🎓 **华东师范大学 · 人工智能硕士在读**（2026.09 –）
>
> 💼 **字节跳动 · 国际化广告与交易部门** — 大数据开发实习生（2026.11 –）｜ TikTok 广告转化归因算法与数据链路优化

## 🎓 学习经历

| 阶段 | 学校 | 专业 | 时间 |
|:----:|------|------|------|
| 硕士 | **华东师范大学** · 计算机科学与技术学院 | 人工智能（保研） | 2026.09 – |
| 本科 | **东北林业大学** · 计算机与人工智能学院 | 数据科学与大数据技术 | 2022 – 2026 |

## 🚀 项目

### 🌐 [StarLab（灵鹿 AI 聚合平台）](https://linglulink.com) &nbsp; ![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white) ![K3s](https://img.shields.io/badge/K3s-FFC61C?style=flat-square&logo=k3s&logoColor=black) ![AWS / Go CDK](https://img.shields.io/badge/AWS_%2F_Go_CDK-FF9900?style=flat-square) ![Lean 4](https://img.shields.io/badge/Lean_4-4B32C3?style=flat-square) ![Production](https://img.shields.io/badge/Production-10B981?style=flat-square)

**国内外双轨云原生 AI 模型聚合与创意工作台** — 面向多模态模型网关（36+ 上游供应商，兼容 OpenAI / Claude / Gemini 协议）、创意画布、Agent 运行时与企业级计费的线上生产平台；主导云原生双轨基础设施、Go 核心网关与媒体流水线、弹性 CI/CD 与 Agentic DevOps 及 Lean 4 形式化验证。

<sub>2026.09 – 2026.12 · 团队闭源生产项目 · 10+ 仓库 / 1,000+ 次工程提交 · [国内站 →](https://linglulink.com) · [海外站 →](https://linglulink.cn)</sub>

<details>
<summary><b>展开工程实践详情（双轨架构 · 高并发媒体链路 · 弹性 CI/CD · Lean 4 形式化验证 · 全栈交付）</b></summary>

<br>

- **双轨云原生架构与 IaC**：
  - **国内生产集群（腾讯云）**：主导从单机 Compose 演进至多节点高可用 K3s 集群（对等控制面、工作负载隔离节点、跨可用区双活边缘 Nginx、托管高可用 MySQL 8.4 与 Redis HA/托管缓存），完成大媒体存储从分布式 FUSE 集群向纯对象存储（COS）+ CDN（签名鉴权）的平滑迁移，实现后端无状态化。
  - **海外全栈架构（AWS Go CDK v2）**：基于 Go CDK v2 编排 `staging` / `prod` 多环境隔离栈（CloudFront + WAFv2 + VPC Origin Internal ALB + ARM64 ECS Fargate 自动扩缩容 + Multi-AZ RDS MySQL / Valkey + S3 OAC + Secrets Manager + SES 事务邮件与声誉告警），通过 0-NAT 架构优化与资源治理将月度基础成本降低 **44.3%**。
- **Go 核心网关、媒体流水线与高并发治理**：
  - 负责核心 Go 网关的会话/API Key 鉴权与分层 RBAC、多上游渠道路由与权重调度、计费账本与自托管 LLM/VLM 内容安全护栏（Shadow Mode + Redis 缓存）及海外原生 S3 / SES / CloudWatch 适配。
  - 设计落地无状态 `file-edge` HMAC 签名分发服务与跨区海外媒体中转池（预签名 PUT 直传对象存储、低速快速熔断、视频边下边传分片重组、配置热重载与 BBR 调优），搭建开环/突发全链路压测套件并推进 **1000 RPS** 级容量调优。
- **弹性 CI/CD 与 Agentic DevOps**：
  - 主导多仓库自托管 Forgejo CI/CD 流水线建设（变更影响面选择性测试、MySQL 8.4 隔离夹具、弹性沙箱 Runner 迁移），建立国内/海外双轨变更隔离门禁与零停机一键发布、零重建摘要晋级（Staging → Prod）及多级回滚体系。
  - 沉淀跨仓库 Coding Agent Skills（双轨发版编排、多 Agent Swarm 自动审校与合并流）并参与建设移动托管 AI 研发工作台（Capacitor + React + 零第三方依赖 Go 控制面与跨云只读监控）。
- **Lean 4 形式化验证**：
  - 独立构建 Lean 4 形式化验证工程，对计费账本、路由熔断、异步媒体任务、多租户鉴权与双轨隔离四大核心域进行状态机数学建模与内核机检证明（**58 条**公理审计定理、**0 `sorry`**，验证 **18 项**安全不变量，定位并规约 **19 项**真实逻辑缺陷）。
- **全栈业务与跨云监控大盘交付**：
  - 参与用户端与管理端（React 19 + TypeScript + Vite）核心交付，涵盖无限画布交互与媒体客户端直传、全量账单/流水异步导出、供给权重路由配置，以及聚合国内 Prometheus 与海外 AWS CloudWatch/ECS 的统一运维可观测大盘。

</details>

### 🔍 [vllm-sniffer](https://github.com/lska367/vllm-sniffer) &nbsp; ![vLLM](https://img.shields.io/badge/vLLM-0080FF?style=flat-square) ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![Stars](https://img.shields.io/github/stars/lska367/vllm-sniffer?style=flat-square&logo=github&label=Stars&color=2563EB)

**非侵入式 vLLM 运行时 tracer** — 观测调度 / 前向 / 采样 / KV cache 压力，定位 `temp=0` 输出不一致的浮点根因；含分析工具（parquet / TTFT / flip 归因）与可视化前端。

<sub>零行为侵入 · 当前主力 · [源码仓库 →](https://github.com/lska367/vllm-sniffer)</sub>

### 📓 [kvcache_research](https://github.com/lska367/kvcache_research) &nbsp; ![KV Cache](https://img.shields.io/badge/KV_Cache-0A7EA4?style=flat-square) ![Status](https://img.shields.io/badge/Status-WIP-E67E22?style=flat-square)

**KV Cache 研究笔记** — 论文精读、测量与复现记录，整理中。

<sub>可复现实验 · [源码仓库 →](https://github.com/lska367/kvcache_research)</sub>

## 🔭 目前在做

- **广告转化归因与数据链路** — TikTok 广告业务的归因算法迭代与数据链路优化（字节跳动实习）
- **KV Cache 量化 + 分层调度策略** — 做可复现的系统设计
- **分布式 LLM 推理与训练** — Ray（Core / Train / Data）、vLLM 源码级调优
- **Kubernetes 分布式推理部署** — vLLM + Mooncake（KV Cache 跨节点传输）容器化实践
- **云原生 AI 平台与形式化工程实践** — 双轨多云基础设施（K3s / AWS Go CDK）、高并发多模态网关与 Lean 4 关键系统不变量验证

## 💼 工作经历

- **字节跳动 · 国际化广告与交易部门** — *大数据开发实习生* ｜ `2026.11 –`
  - 负责 TikTok 广告业务的转化归因算法与数据链路优化
- **益普索（中国）咨询有限公司 · AI Lab** — *AI 算法实习生* ｜ `2025.12 – 2026.02`

## 🌱 技术栈

| 方向 | 技术 |
|:--:|:--:|
| **Data Engineering** | ![Spark](https://img.shields.io/badge/Spark-E25A1C?style=flat-square&logo=apachespark&logoColor=white) ![Flink](https://img.shields.io/badge/Flink-E6526F?style=flat-square&logo=apacheflink&logoColor=white) ![Hive](https://img.shields.io/badge/Hive-FDEE21?style=flat-square&logo=apachehive&logoColor=black) ![Hadoop](https://img.shields.io/badge/Hadoop-66CCFF?style=flat-square&logo=apachehadoop&logoColor=black) ![SQL](https://img.shields.io/badge/SQL-336791?style=flat-square) |
| **LLM Inference** | ![vLLM](https://img.shields.io/badge/vLLM_%28source--level%29-0080FF?style=flat-square) ![KV Cache](https://img.shields.io/badge/KV_Cache-0A7EA4?style=flat-square) ![Quantization / Scheduling](https://img.shields.io/badge/Quantization_%2F_Scheduling-5C4D7D?style=flat-square) |
| **Distributed** | ![Ray](https://img.shields.io/badge/Ray_Core_%2F_Train_%2F_Data-028CF0?style=flat-square&logo=ray&logoColor=white) ![Training & Inference](https://img.shields.io/badge/Training_%26_Inference-37474F?style=flat-square) |
| **Deep Learning** | ![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white) ![HF Transformers](https://img.shields.io/badge/HF_Transformers-FF9D00?style=flat-square&logo=huggingface&logoColor=white) ![PEFT](https://img.shields.io/badge/PEFT_%28LoRA_%2F_QLoRA_%2F_P--tuning%29-6B4FBB?style=flat-square) |
| **LLM Apps** | ![LangChain / LangGraph](https://img.shields.io/badge/LangChain_%2F_LangGraph-1C3C3C?style=flat-square&logo=langchain&logoColor=white) ![Multi-Agent · RAG](https://img.shields.io/badge/Multi--Agent_%C2%B7_RAG-2E8B57?style=flat-square) ![Context Engineering · LLM-as-Judge](https://img.shields.io/badge/Context_Engineering_%C2%B7_LLM--as--Judge-795548?style=flat-square) |
| **Backend & Cloud-Native** | ![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white) ![TypeScript / React](https://img.shields.io/badge/TypeScript_%2F_React-3178C6?style=flat-square&logo=typescript&logoColor=white) ![AWS / Go CDK](https://img.shields.io/badge/AWS_%2F_Go_CDK-FF9900?style=flat-square) ![K3s](https://img.shields.io/badge/K3s-FFC61C?style=flat-square&logo=k3s&logoColor=black) ![Nginx](https://img.shields.io/badge/Nginx-009639?style=flat-square&logo=nginx&logoColor=white) ![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=flat-square&logo=prometheus&logoColor=white) ![Lean 4](https://img.shields.io/badge/Lean_4-4B32C3?style=flat-square) |
| **Storage & Systems** | ![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white) ![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white) ![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white) ![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white) |

## 📈 活跃度信号

<div align="center">

<img src="assets/activity-signal-zh.svg" alt="贡献信号：近 52 周贡献折线 · GitHub 统计 · 常用语言" width="100%" />

</div>

## 🏆 荣誉

- 东北林业大学 2025 年度 **国家励志奖学金**

## 📫 联系

📧 [yangkamboy@outlook.com](mailto:yangkamboy@outlook.com) ｜ 📝 [个人博客](https://lska367.github.io) ｜ 欢迎交流 LLM 推理优化 / 大数据开发相关想法

<br/>

<!-- ================================================================ -->
<!--                           English Version                         -->
<!-- ================================================================ -->

<details>
<summary><b>🇬🇧 English version</b></summary>

<br>

<div align="center">

## Hi there 👋 I'm Kai Yang (lska367)

**✨ Make AI usable everywhere 🌍**

[![Email](https://img.shields.io/badge/email-yangkamboy%40outlook.com-EA4335?style=flat-square&logo=microsoftoutlook&logoColor=white)](mailto:yangkamboy@outlook.com)
[![GitHub](https://img.shields.io/badge/GitHub-lska367-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/lska367)
[![Blog](https://img.shields.io/badge/Blog-lska367.github.io-FF5722?style=flat-square&logo=githubpages&logoColor=white)](https://lska367.github.io)

</div>

> 🎓 **M.S. in Artificial Intelligence** · East China Normal University (2026.09 –)
>
> 💼 **Big Data Development Intern** · ByteDance, International Ads & Transactions (2026.11 –) — TikTok Ads conversion attribution & data pipelines

## 🎓 Education

| Degree | School | Major | Period |
|:------:|--------|-------|--------|
| M.S. | **East China Normal University** · School of Computer Science and Technology | Artificial Intelligence *(recommended admission)* | 2026.09 – |
| B.S. | **Northeast Forestry University** · School of Computer and Artificial Intelligence | Data Science and Big Data Technology | 2022 – 2026 |

## 🚀 Projects

### 🌐 [StarLab (Linglu AI Aggregation Platform)](https://linglulink.com) &nbsp; ![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white) ![K3s](https://img.shields.io/badge/K3s-FFC61C?style=flat-square&logo=k3s&logoColor=black) ![AWS / Go CDK](https://img.shields.io/badge/AWS_%2F_Go_CDK-FF9900?style=flat-square) ![Lean 4](https://img.shields.io/badge/Lean_4-4B32C3?style=flat-square) ![Production](https://img.shields.io/badge/Production-10B981?style=flat-square)

**Dual-track cloud-native AI model aggregation & creative studio platform** — production multi-modal gateway (36+ upstream providers, OpenAI / Claude / Gemini protocol compatible), infinite canvas, agent runtime, and enterprise billing; led dual-track cloud infrastructure, Go gateway & media pipeline, elastic CI/CD & Agentic DevOps, and Lean 4 formal verification.

<sub>2026.09 – 2026.12 · Closed-source team production project · 10+ repos / 1,000+ commits · [CN Site →](https://linglulink.com) · [Global Site →](https://linglulink.cn)</sub>

<details>
<summary><b>Expand engineering highlights (Dual-Track Cloud · Media Pipeline · Elastic CI/CD · Lean 4 Verification · Full-Stack)</b></summary>

<br>

- **Dual-Track Cloud-Native Infrastructure & IaC**:
  - **Mainland China (Tencent Cloud)**: Evolved single-host Compose into a multi-node HA K3s cluster (stacked control plane, isolated workload nodes, cross-AZ active-active edge Nginx, managed HA MySQL 8.4 & Redis HA/managed cache); migrated large media storage from distributed FUSE to pure Object Storage (COS) + signed CDN for fully stateless backend scaling.
  - **Overseas (AWS Go CDK v2)**: Authored multi-environment isolated stacks (`staging` / `prod`: CloudFront + WAFv2 + VPC Origin Internal ALB + ARM64 ECS Fargate autoscaling + Multi-AZ RDS MySQL / Valkey + S3 OAC + Secrets Manager + SES transactional email & reputation alarms); reduced monthly baseline cost by **44.3%** via 0-NAT architecture and resource right-sizing.
- **Go Core Gateway, Media Pipeline & High-Concurrency Engineering**:
  - Built and hardened Go gateway auth & tiered RBAC, multi-upstream weighted routing & probing, enterprise billing ledgers, self-hosted LLM/VLM content-safety guard (shadow mode + Redis cache), and native AWS S3 / SES / CloudWatch integrations.
  - Engineered stateless HMAC `file-edge` egress service and a cross-region media ingest relay pool (presigned PUT direct-to-object-storage, slow-link fast-fail, chunked streaming reassembly, config hot-reload, and BBR tuning), plus an open-loop / burst benchmark suite targeting **1000 RPS** capacity tuning.
- **Elastic CI/CD & Agentic DevOps**:
  - Built self-hosted multi-repo Forgejo CI/CD pipelines (change-impact selective testing, isolated MySQL 8.4 fixtures, elastic sandbox runner migration) with strict CN/Overseas scope-isolation gates, zero-downtime one-click releases, digest-preserving Staging-to-Prod promotion, and multi-level rollbacks.
  - Created cross-repo Coding Agent Skills (dual-track release orchestration and multi-agent Swarm PR review/merge workflows) and contributed to a mobile-hosted AI dev studio (Capacitor + React + zero-dependency Go control plane with cross-cloud read-only monitoring).
- **Lean 4 Formal Verification**:
  - Independently built a Lean 4 verification suite modeling four critical domains (billing ledger, routing & circuit breaking, async media jobs, and multi-tenant / dual-track isolation) with machine-checked kernel proofs (**58** axiom-audited theorems, **0 `sorry`**, **18** verified safety invariants, and **19** real logic bugs with fix specifications).
- **Full-Stack Delivery & Cross-Cloud Observability**:
  - Delivered key React 19 + TypeScript + Vite features across user and admin portals, including infinite-canvas workflows, direct-to-object-storage client uploads, full async ledger/usage exports, supply weight routing configuration, and unified ops dashboards spanning Prometheus and AWS CloudWatch/ECS.

</details>

### 🔍 [vllm-sniffer](https://github.com/lska367/vllm-sniffer) &nbsp; ![vLLM](https://img.shields.io/badge/vLLM-0080FF?style=flat-square) ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![Stars](https://img.shields.io/github/stars/lska367/vllm-sniffer?style=flat-square&logo=github&label=Stars&color=2563EB)

**Non-intrusive vLLM runtime tracer** — observes scheduling / forward / sampling / KV-cache pressure and root-causes `temp=0` output divergence; ships analysis tools (parquet / TTFT / flip attribution) and an offline webapp.

<sub>Zero behavior change · main project · [Repository →](https://github.com/lska367/vllm-sniffer)</sub>

### 📓 [kvcache_research](https://github.com/lska367/kvcache_research) &nbsp; ![KV Cache](https://img.shields.io/badge/KV_Cache-0A7EA4?style=flat-square) ![Status](https://img.shields.io/badge/Status-WIP-E67E22?style=flat-square)

**KV-cache research notes** — paper reading, measurements and reproduction logs, work in progress.

<sub>Reproducible experiments · [Repository →](https://github.com/lska367/kvcache_research)</sub>

## 🔭 Currently

- **Ads conversion attribution & data pipelines** — attribution algorithms and pipeline optimization for TikTok Ads (ByteDance internship)
- **KV cache quantization + layer-wise scheduling** — reproducible system design
- **Distributed LLM inference & training** — Ray (Core / Train / Data), vLLM source-level tuning
- **Kubernetes for distributed inference** — containerized vLLM + Mooncake (cross-node KV cache transfer)
- **Cloud-native AI platform & formal engineering** — dual-track multi-cloud infrastructure (K3s / AWS Go CDK), high-concurrency multi-modal gateways, and Lean 4 invariant verification

## 💼 Experience

- **ByteDance · International Ads & Transactions** — *Big Data Development Intern* ｜ `2026.11 –`
  - Conversion attribution algorithms and data pipeline optimization for TikTok Ads
- **Ipsos (China) · AI Lab** — *AI Algorithm Intern* ｜ `2025.12 – 2026.02`

## 🌱 Tech Stack

| Area | Stack |
|:--:|:--:|
| **Data Engineering** | ![Spark](https://img.shields.io/badge/Spark-E25A1C?style=flat-square&logo=apachespark&logoColor=white) ![Flink](https://img.shields.io/badge/Flink-E6526F?style=flat-square&logo=apacheflink&logoColor=white) ![Hive](https://img.shields.io/badge/Hive-FDEE21?style=flat-square&logo=apachehive&logoColor=black) ![Hadoop](https://img.shields.io/badge/Hadoop-66CCFF?style=flat-square&logo=apachehadoop&logoColor=black) ![SQL](https://img.shields.io/badge/SQL-336791?style=flat-square) |
| **LLM Inference** | ![vLLM](https://img.shields.io/badge/vLLM_%28source--level%29-0080FF?style=flat-square) ![KV Cache](https://img.shields.io/badge/KV_Cache-0A7EA4?style=flat-square) ![Quantization / Scheduling](https://img.shields.io/badge/Quantization_%2F_Scheduling-5C4D7D?style=flat-square) |
| **Distributed** | ![Ray](https://img.shields.io/badge/Ray_Core_%2F_Train_%2F_Data-028CF0?style=flat-square&logo=ray&logoColor=white) ![Training & Inference](https://img.shields.io/badge/Training_%26_Inference-37474F?style=flat-square) |
| **Deep Learning** | ![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white) ![HF Transformers](https://img.shields.io/badge/HF_Transformers-FF9D00?style=flat-square&logo=huggingface&logoColor=white) ![PEFT](https://img.shields.io/badge/PEFT_%28LoRA_%2F_QLoRA_%2F_P--tuning%29-6B4FBB?style=flat-square) |
| **LLM Apps** | ![LangChain / LangGraph](https://img.shields.io/badge/LangChain_%2F_LangGraph-1C3C3C?style=flat-square&logo=langchain&logoColor=white) ![Multi-Agent · RAG](https://img.shields.io/badge/Multi--Agent_%C2%B7_RAG-2E8B57?style=flat-square) ![Context Engineering · LLM-as-Judge](https://img.shields.io/badge/Context_Engineering_%C2%B7_LLM--as--Judge-795548?style=flat-square) |
| **Backend & Cloud-Native** | ![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white) ![TypeScript / React](https://img.shields.io/badge/TypeScript_%2F_React-3178C6?style=flat-square&logo=typescript&logoColor=white) ![AWS / Go CDK](https://img.shields.io/badge/AWS_%2F_Go_CDK-FF9900?style=flat-square) ![K3s](https://img.shields.io/badge/K3s-FFC61C?style=flat-square&logo=k3s&logoColor=black) ![Nginx](https://img.shields.io/badge/Nginx-009639?style=flat-square&logo=nginx&logoColor=white) ![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=flat-square&logo=prometheus&logoColor=white) ![Lean 4](https://img.shields.io/badge/Lean_4-4B32C3?style=flat-square) |
| **Storage & Systems** | ![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white) ![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white) ![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white) ![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white) |

## 📊 Activity Signal

<div align="center">

<img src="assets/activity-signal.svg" alt="Contribution signal: 52-week line chart · GitHub stats · most used languages" width="100%" />


</div>

## 🏆 Honors

- Northeast Forestry University **National Inspirational Scholarship** (2025)

## 📫 Contact

📧 [yangkamboy@outlook.com](mailto:yangkamboy@outlook.com) ｜ 📝 [Blog](https://lska367.github.io) ｜ Open to discuss LLM inference optimization / big data engineering

---

</details>

---

<div align="center">

<sub>© 2026 Kai Yang · 杨锴</sub>

![Profile Views](https://komarev.com/ghpvc/?username=lska367&style=flat-square&color=2563EB&label=profile+views)

</div>
