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

### 🌐 [StarLab（灵鹿 AI 聚合平台）](https://linglulink.com) &nbsp; ![Status](https://img.shields.io/badge/Status-Production-10B981?style=flat-square&labelColor=0F172A) ![Stack](https://img.shields.io/badge/Stack-Go_%C2%B7_K3s_%C2%B7_AWS_CDK_%C2%B7_Lean_4-2563EB?style=flat-square&labelColor=0F172A) ![Period](https://img.shields.io/badge/Period-2026.09_%E2%80%93_2026.12-4F46E5?style=flat-square&labelColor=0F172A)

**国内外双轨云原生 AI 模型聚合与创意工作台** — 兼容 OpenAI / Claude / Gemini 协议的生产级多模态平台，主导双轨云基础设施、Go 核心网关与媒体流水线、弹性 CI/CD 与多 Agent 工程化及 Lean 4 形式化验证。

<a href="https://linglulink.com">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/starlab-card-zh-dark.svg">
    <img src="assets/starlab-card-zh-light.svg" alt="StarLab 灵鹿 AI 聚合平台 — 双轨云原生架构、高并发媒体链路、弹性 CI/CD 与 Lean 4 形式化验证总览" width="100%">
  </picture>
</a>

<sub>团队闭源生产项目 · [国内站 ↗](https://linglulink.com) · [海外站 ↗](https://linglulink.cn) · [设计系统 DESIGN.md →](DESIGN.md)</sub>

<details>
<summary><b>查看分模块技术拆解</b></summary>

<br>

| 模块 | 核心工作 | 关键成果 |
|:----:|----------|----------|
| **双轨云架构** | 国内腾讯云多节点 HA K3s + COS/CDN 迁移；海外 AWS Go CDK v2 多环境隔离栈（CloudFront/WAF/ECS Fargate/RDS/Valkey/SES） | 后端去 FUSE 完全无状态化；海外 0-NAT 降本 **44.3%** |
| **网关与媒体** | Go 多协议路由（36+ 上游）、分层 RBAC、计费账本与 LLM/VLM 内容安全；无状态 `file-edge` 与跨区中转预签名 PUT 直传 | 熔断/分片重组/BBR 调优；开环与突发压测面向 **1000 RPS** |
| **弹性 CI/CD** | 自建 Forgejo 影响面精准测试、MySQL 8.4 隔离夹具、弹性沙箱 Runner；双轨隔离门禁与零停机发布/晋级/回滚 | 跨仓 Coding Agent Swarm 审校流 + 移动托管 AI 研发台 |
| **形式化验证** | Lean 4 建模计费账本、路由熔断、异步媒体任务与多租户/双轨隔离四大核心域并机检证明 | **58 条**公理审计定理（**0 `sorry`**）、**18** 不变量、**19** 缺陷规约 |
| **全栈与监控** | React 19 + TS + Vite 用户端/管理端核心交付（无限画布、客户端直传、全量账单导出、供给权重路由） | 聚合 Prometheus 与 AWS CloudWatch/ECS 统一运维大盘 |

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

### 🌐 [StarLab (Linglu AI Aggregation Platform)](https://linglulink.com) &nbsp; ![Status](https://img.shields.io/badge/Status-Production-10B981?style=flat-square&labelColor=0F172A) ![Stack](https://img.shields.io/badge/Stack-Go_%C2%B7_K3s_%C2%B7_AWS_CDK_%C2%B7_Lean_4-2563EB?style=flat-square&labelColor=0F172A) ![Period](https://img.shields.io/badge/Period-2026.09_%E2%80%93_2026.12-4F46E5?style=flat-square&labelColor=0F172A)

**Dual-track cloud-native AI model aggregation & creative studio** — production multi-modal gateway (OpenAI / Claude / Gemini compatible); led dual-track cloud infrastructure, Go gateway & media pipeline, elastic CI/CD & Agentic DevOps, and Lean 4 formal verification.

<a href="https://linglulink.com">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/starlab-card-en-dark.svg">
    <img src="assets/starlab-card-en-light.svg" alt="StarLab AI Aggregation Platform — Dual-Track Cloud Infra, High-Concurrency Media Pipeline, Elastic CI/CD, and Lean 4 Formal Verification" width="100%">
  </picture>
</a>

<sub>Closed-source team production project · [CN Site ↗](https://linglulink.com) · [Global Site ↗](https://linglulink.cn) · [Design System DESIGN.md →](DESIGN.md)</sub>

<details>
<summary><b>View module-by-module breakdown</b></summary>

<br>

| Module | Core Engineering | Key Impact |
|:------:|------------------|------------|
| **Dual-Track Cloud** | CN: multi-node HA K3s + COS/CDN migration; Global: AWS Go CDK v2 isolated stacks (CloudFront/WAF/ECS Fargate/RDS/Valkey/SES) | Fully stateless backend (de-FUSE); **-44.3%** AWS baseline cost via 0-NAT |
| **Gateway & Media** | Go multi-protocol routing (36+ providers), RBAC, billing ledger & LLM/VLM safety guard; stateless `file-edge` & direct-to-storage relay pool | Fast-fail, chunked streaming & BBR tuning; open-loop benchmarks toward **1000 RPS** |
| **Elastic CI/CD** | Self-hosted Forgejo selective CI, isolated MySQL 8.4 fixtures & elastic sandbox runners; CN/Global scope gates & zero-downtime releases | Multi-agent Swarm PR review/merge skills + mobile-hosted AI dev studio |
| **Formal Proofs** | Lean 4 state-machine modeling & kernel proofs across billing, routing, async jobs, and multi-tenant / dual-track isolation | **58** axiom-audited theorems (**0 `sorry`**), **18** invariants, **19** bug fix specs |
| **Full-Stack & Ops** | React 19 + TS + Vite user & admin portals (infinite canvas, direct client uploads, async ledger exports, weighted supply routing) | Unified ops dashboard spanning Prometheus and AWS CloudWatch/ECS |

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
