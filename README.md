<div align="center">

# Ahmed Salem Bin Shamlh

### Ruby on Rails Backend Developer

**PostgreSQL · API design · Database performance · Reliable systems**

[LinkedIn](https://www.linkedin.com/in/ahmed-bin-shamlh-6b850421a/) · [Public repositories](https://github.com/AhmedSalemBinShamlh?tab=repositories)

</div>

---

## About me

I work on backend systems with Ruby on Rails and PostgreSQL. I enjoy understanding how applications behave under load, making database access more efficient, and building tools that make everyday engineering work easier.

My focus is practical: measure first, improve the implementation, and verify the result with tests.

## Engineering focus

| Area | Technologies & practices |
| :--- | :--- |
| **Backend** | Ruby, Ruby on Rails, Active Record, REST APIs |
| **Data** | PostgreSQL, query plans, indexes, replication, read/write routing |
| **Reliability** | Transactions, concurrency, background jobs, Sidekiq, AWS SQS |
| **Developer experience** | Diagnostics, automated testing, Git, CI/CD |

## Engineering at a glance

The workflow below summarizes the engineering practices I focus on, not the architecture of any private system.

```mermaid
flowchart LR
    A["REST API"] --> B["Ruby on Rails"]
    B --> C["Active Record"]
    C --> D["PostgreSQL primary"]
    C --> E["Read replica"]
    B --> F["Background jobs"]
    F --> G["Sidekiq / SQS"]
    B --> H["Diagnostics & tests"]
    H --> I["Measure and improve"]
```

## Performance improvement loop

A practical improvement method for backend engineering:

```mermaid
flowchart LR
    A["Measure request and DB latency"] --> B["Locate repeated or slow SQL"]
    B --> C["Inspect query plan"]
    C --> D["Change query, index or routing"]
    D --> E["Run regression tests"]
    E --> A
```

## Selected personal projects

These are projects I have actively worked on. Private development projects are described at a high level; their source is not linked here.

| Project | What it does |
| :--- | :--- |
| **Lesh Batee?** | Rails diagnostics tooling for request timings, database queries and primary/replica routing. |
| **Bayshore Rush** | Original arcade racing game for Android and Windows, with 3D tracks, AI racing, abilities and automated builds. |
| **Qisma** | Expense-sharing app with groups, permission roles, split calculations and settlement records; a local prototype. |
| **Final Price** | Android price comparison tool focused on exact product variants and final prices. |
| **Wasla** | Android wearable companion project exploring battery history, phone integration and health data export. |
| **Maqate** | Offline Android video library and player with local file discovery, search and playback controls. |

## Featured project mix

![Featured projects: 4 mobile utilities, 1 developer tool, and 1 racing game.](./assets/featured-projects.svg)

*Counts reflect the six selected personal projects above, not repository size, contribution volume, or skill ratings.*

## Public repository work

- [demo_app](https://github.com/AhmedSalemBinShamlh/demo_app) — Rails and PostgreSQL read/write-routing experiment; adding automated validation of database connections.
- [meshenger-android](https://github.com/AhmedSalemBinShamlh/meshenger-android) — Open-source Android fork; added verified build automation for both Google and F-Droid variants.

## Public repository languages

![Language composition of the public demo_app repository, from GitHub's language byte counts.](./assets/demo-app-languages.svg)

*Snapshot of [demo_app](https://github.com/AhmedSalemBinShamlh/demo_app) on 26 December 2026. GitHub measures bytes by language; this chart does not represent my skill levels, private repositories, or individual contribution counts.*

---

<div align="center">

**Build. Measure. Improve.**

</div>
