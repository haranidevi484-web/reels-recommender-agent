"""
Curated High-Signal Tech Reel Catalog and Anti-Hype Knowledge Base (v4.0 Ultra).
"""

from typing import List, Dict
from models import Reel, Category, Difficulty, LearningLadderNode

TECH_REELS_CATALOG: List[Reel] = [
    # -------------------------------------------------------------
    # DSA (Data Structures & Algorithms)
    # -------------------------------------------------------------
    Reel(
        id="dsa_01",
        title="Visualizing Invert Binary Tree: Why It's Just a Call Stack in Reverse",
        creator="AlgoVisuals",
        duration_seconds=58,
        primary_genre="Algorithm Visualization",
        transcript="Interviewer asks you to invert a binary tree. Don't panic! It's literally 3 lines. Swap left and right child, then recursively call left, then right. Look at the call stack: we traverse depth-first, reach null leaf nodes, and swap pointers on the way back up. Time complexity O(N), Space complexity O(H) for recursion stack.",
        visual_cues="Smooth 3D glowing animation of tree nodes flipping mirror-image with side-by-side call stack visualization.",
        tags=["dsa", "binary-tree", "recursion", "algorithms", "coding-interview", "visual-learning"],
        is_educational=True,
        signal_to_noise_score=0.95,
        is_hype_clickbait=False,
        target_category=Category.DSA,
        difficulty=Difficulty.BEGINNER,
        learning_takeaway="Demystifies recursive tree traversals by connecting whiteboard panic to intuitive call stack frames.",
        prerequisites=["Basic Pointers", "Call Stack Basics"],
        related_concepts=["Tree Inversion", "Post-Order Traversal", "Heap Sort", "Trie Nodes"],
        learning_value=0.95,
        ladder_nodes=[
            LearningLadderNode(1, "Call Stack Frames & Recursion Base Cases", Difficulty.BEGINNER, "15 mins", "None", "dsa_01", "Understanding how recursion allocates stack frames."),
            LearningLadderNode(2, "Binary Tree Node Pointer Manipulation", Difficulty.BEGINNER, "20 mins", "Call Stack", "dsa_01", "Swapping left and right children recursively."),
            LearningLadderNode(3, "Depth-First vs Breadth-First Space Complexity", Difficulty.INTERMEDIATE, "30 mins", "Tree Traversals", "dsa_01", "Analyzing O(H) recursion stack vs O(W) BFS queue."),
            LearningLadderNode(4, "Iterative Inversion with Explicit Stacks", Difficulty.INTERMEDIATE, "45 mins", "Pointers & Loops", "dsa_02", "Eliminating recursion stack overflows in production."),
            LearningLadderNode(5, "Spatial Partitioning & Tree Balancing (AVL/Red-Black)", Difficulty.ADVANCED, "60 mins", "Tree Traversals", "other_01", "Self-balancing structures in production databases.")
        ]
    ),
    Reel(
        id="dsa_02",
        title="Hash Map Collision Resolution in 60s: Chaining vs Open Addressing",
        creator="CSBytes",
        duration_seconds=55,
        primary_genre="Algorithm Visualization",
        transcript="What happens when two different keys hash to index 4? Option 1: Chaining — put a linked list or red-black tree in the bucket. Option 2: Open Addressing with Linear Probing — step forward until you find an empty slot. Watch how clustering kills O(1) lookups if load factor exceeds 0.75!",
        visual_cues="Animated memory array showing hash collisions and pointer chains forming in real time.",
        tags=["dsa", "hashmap", "time-complexity", "data-structures", "memory"],
        is_educational=True,
        signal_to_noise_score=0.92,
        is_hype_clickbait=False,
        target_category=Category.DSA,
        difficulty=Difficulty.INTERMEDIATE,
        learning_takeaway="Explains how hash maps maintain constant-time access under memory constraints.",
        prerequisites=["Array Indexing", "Modulo Arithmetic"],
        related_concepts=["Hash Functions", "Load Factors", "Robin Hood Hashing", "Consistent Hashing"],
        learning_value=0.92
    ),

    # -------------------------------------------------------------
    # HLD (High-Level System Design)
    # -------------------------------------------------------------
    Reel(
        id="hld_01",
        title="How Discord Scales to 5 Million Concurrent Voice Users with Elixir & Rust",
        creator="SystemArchitects",
        duration_seconds=64,
        primary_genre="System Design Breakdown",
        transcript="How does Discord handle voice chat for millions without server melt? They don't use monolithic threads. They use the Erlang BEAM VM where each voice room is an isolated lightweight process consuming only a few kilobytes. For heavy audio routing, they drop down into Native Implemented Functions in Rust for zero-cost memory safety!",
        visual_cues="Animated architecture diagram showing client websockets connecting to Erlang BEAM actor processes and Rust routing nodes.",
        tags=["system-design", "hld", "distributed-systems", "concurrency", "discord-architecture", "backend"],
        is_educational=True,
        signal_to_noise_score=0.96,
        is_hype_clickbait=False,
        target_category=Category.HLD,
        difficulty=Difficulty.INTERMEDIATE,
        learning_takeaway="Teaches actor-model concurrency and polyglot architecture in high-throughput real-world systems.",
        prerequisites=["WebSockets Basics", "Concurrency Models"],
        related_concepts=["Actor Model", "Erlang BEAM", "Rust NIFs", "WebRTC Scalability"],
        learning_value=0.96
    ),
    Reel(
        id="hld_02",
        title="Database Connection Pools Explained with Coffee Shop Baristas",
        creator="ByteSizeBackend",
        duration_seconds=52,
        primary_genre="Engineering Analogy",
        transcript="If 1000 customers burst into a coffee shop, you don't hire 1000 baristas on the spot — you would run out of space and crash! Instead, you have a fixed team of 10 baristas serving the queue. That's a database connection pool like HikariCP. Creating a TCP connection & SSL handshake is expensive; pooling keeps warm connections ready!",
        visual_cues="Playful coffee shop animation showing customer queue vs warm barista slots, transitioning to PostgreSQL connection pool metrics.",
        tags=["system-design", "database", "backend", "connection-pool", "scalability", "postgresql"],
        is_educational=True,
        signal_to_noise_score=0.94,
        is_hype_clickbait=False,
        target_category=Category.HLD,
        difficulty=Difficulty.BEGINNER,
        learning_takeaway="Builds mental model for resource pooling, socket overhead, and backpressure in backend design.",
        prerequisites=["Database Basics", "TCP Handshakes"],
        related_concepts=["HikariCP", "PgBouncer", "Connection Timeouts", "Socket Exhaustion"],
        learning_value=0.94,
        ladder_nodes=[
            LearningLadderNode(1, "TCP Handshake Cost & Socket Saturation", Difficulty.BEGINNER, "15 mins", "None", "hld_02", "Why opening TCP sockets per query exhausts OS file descriptors."),
            LearningLadderNode(2, "Connection Pool Warmup & Sizing Formulas", Difficulty.BEGINNER, "20 mins", "TCP Sockets", "hld_02", "Applying (CoreCount * 2) + EffectiveSpindleCount sizing."),
            LearningLadderNode(3, "Backpressure & Queue Eviction Policies", Difficulty.INTERMEDIATE, "35 mins", "Pooling Sizing", "hld_02", "Preventing cascading timeouts under burst traffic."),
            LearningLadderNode(4, "Distributed Proxy Pooling with PgBouncer", Difficulty.INTERMEDIATE, "45 mins", "Database Internals", "cloud_01", "Scaling pooled connections across Kubernetes pods."),
            LearningLadderNode(5, "Sharded High-Availability Database Fabrics", Difficulty.ADVANCED, "60 mins", "Distributed Proxies", "hld_01", "Multi-region replication and split-brain consensus.")
        ]
    ),

    # -------------------------------------------------------------
    # Java & JVM Internals
    # -------------------------------------------------------------
    Reel(
        id="java_01",
        title="JVM Under the Hood: What Actually Happens to Bytecode During JIT Compilation",
        creator="DeepJava",
        duration_seconds=60,
        primary_genre="Runtime Internals",
        transcript="Ever wonder why Java takes a moment to warm up before running at near C++ speed? The JVM starts in interpreted mode counting execution counters. When a method gets 'hot', the C2 Just-In-Time compiler kicks in, inlining methods and compiling bytecode directly into optimized x86 machine code instructions!",
        visual_cues="Step-by-step breakdown of Java Source -> Bytecode (.class) -> JVM Interpreter -> Hotspot C1/C2 JIT -> Machine Code.",
        tags=["java", "jvm", "compilers", "performance", "systems-programming", "jit"],
        is_educational=True,
        signal_to_noise_score=0.93,
        is_hype_clickbait=False,
        target_category=Category.JAVA,
        difficulty=Difficulty.INTERMEDIATE,
        learning_takeaway="Transforms Java from a 'slow syntax language' into an appreciation of adaptive runtime optimization.",
        prerequisites=["Java Basics", "Compiler Overview"],
        related_concepts=["HotSpot C1/C2", "Method Inlining", "Escape Analysis", "GraalVM Ahead-of-Time"],
        learning_value=0.93,
        ladder_nodes=[
            LearningLadderNode(1, "Java Source to Bytecode Verification (.class)", Difficulty.BEGINNER, "15 mins", "Java Syntax", "java_01", "Understanding how javac generates portable bytecode."),
            LearningLadderNode(2, "Interpreter Mode & Execution Invocation Counters", Difficulty.BEGINNER, "20 mins", "Bytecode", "java_01", "How the JVM tracks method invocation frequency."),
            LearningLadderNode(3, "Tiered JIT Compilation: Client C1 vs Server C2", Difficulty.INTERMEDIATE, "35 mins", "Interpreter", "java_01", "Deoptimizations, inlining, and dead-code elimination."),
            LearningLadderNode(4, "Escape Analysis & Scalar Replacement", Difficulty.INTERMEDIATE, "45 mins", "C2 Compiler", "java_02", "Allocating objects directly on the stack instead of heap."),
            LearningLadderNode(5, "Production Profiling with async-profiler & Flame Graphs", Difficulty.ADVANCED, "60 mins", "JIT Internals", "java_02", "Locating CPU safepoint pauses and CPU cache stalls.")
        ]
    ),
    Reel(
        id="java_02",
        title="Java Memory Model & Garbage Collection: G1GC vs ZGC Visualized",
        creator="ByteCodeMaster",
        duration_seconds=62,
        primary_genre="Memory Management",
        transcript="Why do enterprise Java apps stutter during peak traffic? Stop-the-world GC pauses! G1GC divides the heap into regional blocks. Modern ZGC uses colored pointers and load barriers to compact multi-terabyte heaps concurrently with application threads, keeping pause times under 1 millisecond!",
        visual_cues="Heap visualizer showing Eden, Survivor, Tenured regions, with animated colored pointer compaction.",
        tags=["java", "garbage-collection", "memory-management", "zgc", "performance-tuning"],
        is_educational=True,
        signal_to_noise_score=0.91,
        is_hype_clickbait=False,
        target_category=Category.JAVA,
        difficulty=Difficulty.ADVANCED,
        learning_takeaway="Demystifies production memory tuning and concurrent garbage collection."
    ),

    # -------------------------------------------------------------
    # AI & Machine Learning Systems
    # -------------------------------------------------------------
    Reel(
        id="ai_01",
        title="LLM Quantization Demystified: How 4-bit GGUF Fits an 8B Model in 4GB RAM",
        creator="EdgeAILab",
        duration_seconds=57,
        primary_genre="AI Systems & Quantization",
        transcript="Normally, an 8 billion parameter model stored in 16-bit floats needs 16 GB of VRAM. With 4-bit quantization, we map continuous float weights into discrete 16 integer bins with scaling factors. Memory drops by 75% while maintaining 99% accuracy! That is how you run Llama 3 on your phone or $50 SBC.",
        visual_cues="Quantization grid showing 16-bit floating point spectrum compressing into 4-bit integer buckets without quality degradation.",
        tags=["ai", "llm", "quantization", "gguf", "edge-computing", "machine-learning"],
        is_educational=True,
        signal_to_noise_score=0.95,
        is_hype_clickbait=False,
        target_category=Category.AI,
        difficulty=Difficulty.INTERMEDIATE,
        learning_takeaway="Explains the numerical precision and systems engineering making local AI accessible.",
        prerequisites=["Floating Point Numbers", "Matrix Multiplication"],
        related_concepts=["AWQ Quantization", "llama.cpp", "ARM NEON SIMD", "Perplexity Benchmarks"],
        learning_value=0.95,
        ladder_nodes=[
            LearningLadderNode(1, "Floating Point FP32/FP16 Memory Footprints", Difficulty.BEGINNER, "15 mins", "Binary Math", "ai_01", "Calculating parameter storage requirements."),
            LearningLadderNode(2, "Linear Quantization Scales & Zero Points", Difficulty.BEGINNER, "25 mins", "FP16 Math", "ai_01", "Mapping floating ranges into integer buckets."),
            LearningLadderNode(3, "GGUF Format & Matrix Tensor Block Structures", Difficulty.INTERMEDIATE, "35 mins", "Quantization", "ai_01", "Zero-copy mmap loading into unified memory."),
            LearningLadderNode(4, "Activation Quantization (AWQ) vs Weight-Only", Difficulty.INTERMEDIATE, "45 mins", "GGUF Tensors", "ai_02", "Protecting salient outlier weights from quantization noise."),
            LearningLadderNode(5, "Local Edge Inference Acceleration with llama.cpp & vLLM", Difficulty.ADVANCED, "60 mins", "SIMD Kernels", "hw_01", "Kernel fusion and continuous batching.")
        ]
    ),
    Reel(
        id="ai_02",
        title="Transformer Self-Attention Visualized: Query, Key, Value in 60 Seconds",
        creator="NeuralVisuals",
        duration_seconds=60,
        primary_genre="Deep Learning Foundations",
        transcript="How does ChatGPT know 'bank' in 'river bank' is not a financial building? Self-Attention! Every word generates a Query, Key, and Value vector. We take the dot product of Query and Key to get an attention heatmap score, then multiply by Values to dynamically blend contextual meaning across sentences.",
        visual_cues="Interactive attention matrix glowing as words pass context vectors back and forth in real-time 3D animation.",
        tags=["ai", "transformers", "attention-mechanism", "nlp", "deep-learning"],
        is_educational=True,
        signal_to_noise_score=0.97,
        is_hype_clickbait=False,
        target_category=Category.AI,
        difficulty=Difficulty.INTERMEDIATE,
        learning_takeaway="Breaks down foundational transformer math into an intuitive relational mechanism."
    ),

    # -------------------------------------------------------------
    # Hardware & Computer Architecture
    # -------------------------------------------------------------
    Reel(
        id="hw_01",
        title="Unified Memory vs PCIe VRAM: Why Apple Silicon GPUs Share System RAM with Zero Bus Latency",
        creator="SiliconBreakdown",
        duration_seconds=54,
        primary_genre="Hardware Architecture",
        transcript="Traditional PCs bottleneck CPU-to-GPU data transfers over PCIe buses at 32 GB/s. Apple Silicon puts CPU, GPU, and Neural Engine on a single SoC sharing up to 128 GB of unified memory at 400 GB/s with zero-copy memory transfers! This is why running large AI models locally is so fast without dedicated desktop GPUs.",
        visual_cues="SoC die layout comparison: Discrete PCIe motherboard bus vs Apple M-Series unified memory fabric.",
        tags=["hardware", "apple-silicon", "gpu", "computer-architecture", "memory-bandwidth"],
        is_educational=True,
        signal_to_noise_score=0.96,
        is_hype_clickbait=False,
        target_category=Category.HARDWARE,
        difficulty=Difficulty.INTERMEDIATE,
        learning_takeaway="Explains modern SoC memory architecture and data transfer bottlenecks.",
        prerequisites=["Computer Architecture Basics", "PCIe Bus Overview"],
        related_concepts=["Unified Memory", "Zero-Copy", "Memory Bandwidth", "Thermal Throttling"],
        learning_value=0.96
    ),
    Reel(
        id="hw_02",
        title="Why CPU Cache Lines (L1/L2/L3) Make Arrays 10x Faster Than Linked Lists",
        creator="HardwareToCode",
        duration_seconds=50,
        primary_genre="Systems Performance",
        transcript="Why do senior engineers prefer contiguous arrays over linked lists? CPU Cache Lines! The CPU doesn't read 1 byte from RAM; it fetches 64-byte cache lines into L1. Array elements sit adjacent in RAM, causing instant cache hits. Linked list nodes are scattered, triggering slow 200-cycle RAM stall misses on every pointer hop!",
        visual_cues="Animation of CPU L1/L2/L3 cache blocks filling seamlessly with array blocks vs linked list cache misses stalling CPU pipeline.",
        tags=["hardware", "cpu-cache", "performance", "systems-programming", "data-structures"],
        is_educational=True,
        signal_to_noise_score=0.96,
        is_hype_clickbait=False,
        target_category=Category.HARDWARE,
        difficulty=Difficulty.INTERMEDIATE,
        learning_takeaway="Connects abstract data structures to physical CPU hardware execution reality."
    ),

    # -------------------------------------------------------------
    # Cybersecurity & Memory Safety
    # -------------------------------------------------------------
    Reel(
        id="sec_01",
        title="Buffer Overflow in 60 Seconds: How Memory Overwrite Hijacks Instruction Pointer",
        creator="SecByte",
        duration_seconds=56,
        primary_genre="Cybersecurity Exploit Breakdown",
        transcript="How did hackers exploit the classic C strcpy vulnerability? On the call stack, local variables sit directly next to the saved Return Address pointer (EIP). If you pass 64 bytes into a 16-byte buffer without bounds checking, the excess bytes overwrite the return address, redirecting CPU execution to malicious shellcode!",
        visual_cues="Animated memory stack diagram showing buffer filling up, overflowing into base pointer and return address.",
        tags=["cybersecurity", "buffer-overflow", "memory-safety", "c-programming", "security"],
        is_educational=True,
        signal_to_noise_score=0.94,
        is_hype_clickbait=False,
        target_category=Category.CYBERSECURITY,
        difficulty=Difficulty.INTERMEDIATE,
        learning_takeaway="Teaches foundational memory safety and why modern languages enforce bounds checking.",
        prerequisites=["C Pointers", "Stack Frames"],
        related_concepts=["Instruction Pointer (EIP)", "ASLR", "Stack Canaries", "Rust Memory Safety"],
        learning_value=0.94,
        ladder_nodes=[
            LearningLadderNode(1, "Call Stack Frame Memory Layout & EIP", Difficulty.BEGINNER, "15 mins", "Stack Basics", "sec_01", "Understanding how local buffers and return addresses coexist."),
            LearningLadderNode(2, "Unchecked Bounds & Memory Corruptions", Difficulty.BEGINNER, "20 mins", "C Pointers", "sec_01", "Analyzing strcpy and gets vulnerability vectors."),
            LearningLadderNode(3, "OS Protections: ASLR & Stack Canaries", Difficulty.INTERMEDIATE, "35 mins", "Exploit Mechanics", "sec_01", "How compilers and kernels detect stack tampering."),
            LearningLadderNode(4, "Non-Executable Stacks (DEP/NX) & Return-Oriented Programming (ROP)", Difficulty.INTERMEDIATE, "45 mins", "ASLR", "sec_01", "Chaining gadget pointers to bypass NX."),
            LearningLadderNode(5, "Compile-Time Memory Safety in Rust & Modern Systems", Difficulty.ADVANCED, "60 mins", "ROP", "hld_01", "Borrow checker, lifetimes, and zero-cost safety.")
        ]
    ),
    Reel(
        id="sec_02",
        title="OAuth2 & JWT Signatures: How Token-Based Auth Prevents Session Hijacking",
        creator="WebSecurityDev",
        duration_seconds=53,
        primary_genre="Web Security",
        transcript="When you log in with Google, how does your backend know the request is legit without calling Google on every click? A JSON Web Token! The header, payload, and cryptographic HMAC signature. If a hacker alters the user_id in the payload, the signature check fails immediately!",
        visual_cues="Interactive token splitting into Header, Payload, Signature with visual cryptographic verification lock.",
        tags=["cybersecurity", "oauth2", "jwt", "auth", "web-security", "cryptography"],
        is_educational=True,
        signal_to_noise_score=0.92,
        is_hype_clickbait=False,
        target_category=Category.CYBERSECURITY,
        difficulty=Difficulty.BEGINNER,
        learning_takeaway="Builds practical security understanding of modern web authentication and cryptographic signatures."
    ),

    # -------------------------------------------------------------
    # Cloud & DevOps
    # -------------------------------------------------------------
    Reel(
        id="cloud_01",
        title="Kubernetes Pod Lifecycle: From Init Containers to Graceful SIGTERM",
        creator="CloudNativeOps",
        duration_seconds=58,
        primary_genre="Cloud & DevOps",
        transcript="What actually happens when Kubernetes deploys your new container image? Kubelet downloads the image, starts Init Containers to run database migrations, checks Readiness Probes before routing live user traffic, and when deploying a new version, sends SIGTERM with a 30-second grace period to drain active HTTP requests without dropping a single packet!",
        visual_cues="Kubernetes cluster animation showing rolling pod replacement, readiness probe traffic gates, and graceful connection drains.",
        tags=["cloud", "kubernetes", "devops", "docker", "microservices", "reliability"],
        is_educational=True,
        signal_to_noise_score=0.91,
        is_hype_clickbait=False,
        target_category=Category.CLOUD,
        difficulty=Difficulty.INTERMEDIATE,
        learning_takeaway="Explains robust zero-downtime rolling updates and microservice orchestration."
    ),

    # -------------------------------------------------------------
    # Career & Engineering Craft
    # -------------------------------------------------------------
    Reel(
        id="career_01",
        title="Beyond LeetCode: How to Showcase Real Distributed Systems on GitHub",
        creator="SeniorArchitect",
        duration_seconds=59,
        primary_genre="Career Advice",
        transcript="Stop uploading 500 LeetCode solutions to GitHub. Hiring managers skim past them. What actually gets interviews? A real production project: a rate-limited REST API with Redis, structured logging with Prometheus metrics, Docker compose setup, and GitHub Actions CI/CD pipeline with integration tests. That proves you write production code!",
        visual_cues="Side-by-side comparison of generic LeetCode repo vs production-grade system repo with architecture diagrams, CI badge, and benchmarks.",
        tags=["career", "github", "portfolio", "interview-prep", "software-craftsmanship"],
        is_educational=True,
        signal_to_noise_score=0.95,
        is_hype_clickbait=False,
        target_category=Category.CAREER,
        difficulty=Difficulty.BEGINNER,
        learning_takeaway="Actionable guidance on transitioning from theoretical student to employable software craftsman."
    ),
    Reel(
        id="career_02",
        title="Engineering Craft: Why Clean Code & Refactoring Save Deadlines Before Production Outages",
        creator="CraftsmanDev",
        duration_seconds=55,
        primary_genre="Software Engineering Practices",
        transcript="Junior developers rush to write code. Senior developers take time to refactor. Why? Because 80% of software costs happen in maintenance! By extracting helper functions, naming domain concepts clearly, and writing regression tests, you prevent the high-severity production latency outages that wake engineers at 3 AM.",
        visual_cues="Refactoring demo transforming a 200-line messy function into modular, self-documenting clean code with green unit test suites.",
        tags=["career", "clean-code", "refactoring", "software-engineering", "best-practices"],
        is_educational=True,
        signal_to_noise_score=0.93,
        is_hype_clickbait=False,
        target_category=Category.CAREER,
        difficulty=Difficulty.BEGINNER,
        learning_takeaway="Instills industry-standard engineering discipline and code cleanliness principles."
    ),

    # -------------------------------------------------------------
    # Other / Graphics & Spatial Computing
    # -------------------------------------------------------------
    Reel(
        id="other_01",
        title="3D Graphics & Spatial Partitioning (BVH): How Ray Tracing Calculates 60 FPS",
        creator="GraphicsLab",
        duration_seconds=61,
        primary_genre="Computer Graphics Foundations",
        transcript="If a game scene has 5 million triangles, testing every ray against every triangle would require 10 billion checks per frame — your computer would freeze! Instead, Bounding Volume Hierarchies wrap geometry into hierarchical boxes. Rays test parent boxes first and skip 99.9% of geometry, cutting calculations from O(N) to O(log N)!",
        visual_cues="3D ray tracing camera shooting rays through hierarchical bounding boxes, culling millions of off-screen triangles instantly.",
        tags=["computer-graphics", "ray-tracing", "bvh", "algorithms", "game-dev", "spatial-partitioning"],
        is_educational=True,
        signal_to_noise_score=0.95,
        is_hype_clickbait=False,
        target_category=Category.OTHER,
        difficulty=Difficulty.INTERMEDIATE,
        learning_takeaway="Connects gaming excitement to spatial data structures and graphics pipeline math."
    )
]

CATALOG_BY_ID: Dict[str, Reel] = {r.id: r for r in TECH_REELS_CATALOG}