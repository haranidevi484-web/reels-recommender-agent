"""
Curated High-Signal Tech Reel Catalog and Anti-Hype Knowledge Base.
"""

from typing import List
from models import Reel, Category, Difficulty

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
        learning_takeaway="Demystifies recursive tree traversals by connecting whiteboard panic to intuitive call stack frames."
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
        learning_takeaway="Explains how hash maps maintain constant-time access under memory constraints."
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
        learning_takeaway="Teaches actor-model concurrency and polyglot architecture in high-throughput real-world systems."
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
        learning_takeaway="Builds mental model for resource pooling, socket overhead, and backpressure in backend design."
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
        learning_takeaway="Transforms Java from a 'slow syntax language' into an appreciation of adaptive runtime optimization."
    ),
    Reel(
        id="java_02",
        title="Java Memory Model & Garbage Collection: G1GC vs ZGC Visualized",
        creator="DeepJava",
        duration_seconds=58,
        primary_genre="Memory Management",
        transcript="Stop-the-world GC pauses used to freeze enterprise servers for seconds. Modern Java uses generational ZGC with colored pointers and load barriers. Memory is split into regions, and compaction happens concurrently with application threads — keeping pause times under 1 millisecond regardless of terabyte heap size!",
        visual_cues="Visual heap memory map showing Eden, Survivor, Tenured spaces and colored pointers shifting during concurrent mark-and-sweep.",
        tags=["java", "garbage-collection", "memory-management", "jvm", "performance"],
        is_educational=True,
        signal_to_noise_score=0.91,
        is_hype_clickbait=False,
        target_category=Category.JAVA,
        difficulty=Difficulty.ADVANCED,
        learning_takeaway="Demystifies production memory tuning and concurrent garbage collection."
    ),

    # -------------------------------------------------------------
    # AI & Machine Learning Foundations
    # -------------------------------------------------------------
    Reel(
        id="ai_01",
        title="LLM Quantization Demystified: How 4-bit GGUF Fits an 8B Model in 4GB RAM",
        creator="EdgeAIInsights",
        duration_seconds=62,
        primary_genre="AI Systems & Optimization",
        transcript="How can an 8-Billion parameter AI model run smoothly on a MacBook or Raspberry Pi? Normally, each weight is a 16-bit float taking 16GB VRAM. With 4-bit quantization (AWQ/GGUF), we map 16 floating-point values into 4-bit integers with a scaling factor. You lose less than 1% perplexity while slashing memory by 75%!",
        visual_cues="Matrix weights shrinking from 16-bit binary representation into compressed 4-bit integer bins with live inference speed comparison.",
        tags=["ai", "llm", "quantization", "edge-computing", "machine-learning", "hardware-acceleration"],
        is_educational=True,
        signal_to_noise_score=0.95,
        is_hype_clickbait=False,
        target_category=Category.AI,
        difficulty=Difficulty.INTERMEDIATE,
        learning_takeaway="Explains the numerical precision and systems engineering making local AI accessible."
    ),
    Reel(
        id="ai_02",
        title="Transformer Self-Attention Visualized: Query, Key, Value in 60 Seconds",
        creator="MLVisualized",
        duration_seconds=59,
        primary_genre="Deep Learning Visualizer",
        transcript="How does ChatGPT know that 'it' in 'The animal didn't cross the street because it was tired' refers to the animal? Self-attention! Every word generates a Query, Key, and Value vector. Multiplying Query by Key yields attention weights — creating a soft lookup table that dynamically links context across the sentence.",
        visual_cues="Attention matrix heatmap showing tokens interacting and vector dot products lighting up between 'it' and 'animal'.",
        tags=["ai", "transformers", "attention-mechanism", "deep-learning", "nlp"],
        is_educational=True,
        signal_to_noise_score=0.97,
        is_hype_clickbait=False,
        target_category=Category.AI,
        difficulty=Difficulty.INTERMEDIATE,
        learning_takeaway="Breaks down foundational transformer math into an intuitive relational mechanism."
    ),

    # -------------------------------------------------------------
    # Hardware & Systems Engineering
    # -------------------------------------------------------------
    Reel(
        id="hw_01",
        title="Unified Memory vs PCIe VRAM: Why Apple Silicon GPUs Share System RAM with Zero Bus Latency",
        creator="HardwareArchitect",
        duration_seconds=63,
        primary_genre="Computer Architecture",
        transcript="Why can an M3 Max load 128GB AI models while a discrete RTX 4090 caps at 24GB VRAM? Traditional PCs have CPU RAM and GPU VRAM separated by a PCIe bus bottleneck. Apple Silicon uses unified system-on-chip memory: CPU, GPU, and Neural Engine access the exact same physical memory pool with 400 GB/s bandwidth without copying data across PCIe!",
        visual_cues="Side-by-side motherboard comparison showing CPU-to-PCIe-to-GPU data pipeline vs unified SoC shared memory fabric.",
        tags=["hardware", "computer-architecture", "gpu", "apple-silicon", "memory-bandwidth", "systems"],
        is_educational=True,
        signal_to_noise_score=0.96,
        is_hype_clickbait=False,
        target_category=Category.HARDWARE,
        difficulty=Difficulty.INTERMEDIATE,
        learning_takeaway="Explains modern SoC memory architecture and data transfer bottlenecks."
    ),
    Reel(
        id="hw_02",
        title="Why CPU Cache Lines (L1/L2/L3) & Spatial Locality Make Arrays 10x Faster Than Linked Lists",
        creator="SystemsUnderground",
        duration_seconds=57,
        primary_genre="Low-Level Performance",
        transcript="On paper, inserting into a Linked List is O(1) and Array is O(N). So why are Arrays 10x faster in real benchmarks? CPU Cache Lines! When CPU reads memory, it fetches an entire 64-byte chunk into L1 cache. Array elements sit contiguously, causing 100% cache hits. Linked list nodes are scattered across RAM, triggering slow cache misses every hop!",
        visual_cues="Animated CPU cache line fetching contiguous memory blocks vs jumping pointers across fragmented heap memory.",
        tags=["hardware", "cpu-cache", "dsa", "c-plus-plus", "memory-locality", "performance"],
        is_educational=True,
        signal_to_noise_score=0.96,
        is_hype_clickbait=False,
        target_category=Category.HARDWARE,
        difficulty=Difficulty.INTERMEDIATE,
        learning_takeaway="Connects abstract data structures to physical CPU hardware execution reality."
    ),

    # -------------------------------------------------------------
    # Cybersecurity
    # -------------------------------------------------------------
    Reel(
        id="sec_01",
        title="Buffer Overflow in 60 Seconds: How Memory Overwrite Hijacks the Instruction Pointer",
        creator="SecurityExploits",
        duration_seconds=59,
        primary_genre="Exploit Analysis",
        transcript="How does a hacker take over a server just by sending a long string? Look at the stack frame: local variables sit right below the saved Return Address (EIP). If C function uses gets() without bounds checking, extra bytes overflow the buffer, overwrite EIP with shellcode address, and execute malicious commands!",
        visual_cues="Stack memory layout showing buffer filling up, spilling over into the return address pointer, and redirection to shellcode payload.",
        tags=["cybersecurity", "buffer-overflow", "memory-safety", "c", "ethical-hacking"],
        is_educational=True,
        signal_to_noise_score=0.94,
        is_hype_clickbait=False,
        target_category=Category.CYBERSECURITY,
        difficulty=Difficulty.INTERMEDIATE,
        learning_takeaway="Teaches foundational memory safety and why modern languages enforce bounds checking."
    ),
    Reel(
        id="sec_02",
        title="OAuth2 & JWT Signatures: How Token-Based Auth Prevents Session Hijacking",
        creator="AuthSec",
        duration_seconds=54,
        primary_genre="Web Security",
        transcript="When you click 'Sign in with Google', your password never touches the app. Instead, Google hands the client a signed JSON Web Token (JWT). The backend verifies the cryptographic HMAC signature using a public key without querying a database. If an attacker tampers with the payload, the signature hash breaks instantly!",
        visual_cues="Three-part JWT (Header, Payload, Signature) color-coded and decrypted live, demonstrating signature verification math.",
        tags=["cybersecurity", "oauth2", "jwt", "web-security", "authentication", "api"],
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
        creator="CloudCraft",
        duration_seconds=56,
        primary_genre="Cloud Infrastructure",
        transcript="What happens when Kubernetes deploys a new version of your app with zero downtime? Kubelet schedules the pod, runs Init Containers to check database readiness, starts the main container, and evaluates Readiness Probes before routing traffic. When scaling down, it sends SIGTERM, allowing in-flight requests 30s to finish!",
        visual_cues="Animated Kubernetes cluster nodes with pods starting, health probes flashing green, and ingress traffic switching smoothly.",
        tags=["cloud", "kubernetes", "devops", "containers", "backend-infrastructure"],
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
        title="Beyond LeetCode: How to Showcase Real Distributed Systems & Production Craft on GitHub",
        creator="TechLeadMentor",
        duration_seconds=61,
        primary_genre="Career Strategy & Portfolio",
        transcript="Every student has a To-Do app or cloned LeetCode solutions on GitHub. Hiring managers skip them. What gets you hired is building a small project that handles real engineering problems: rate limiting with Redis token buckets, Dockerized CI/CD pipeline, structured logging, and integration tests. Show you write production-grade code!",
        visual_cues="Screen recording comparing a generic calculator repo vs a clean, well-architected API repo with docs, CI badges, and load test graphs.",
        tags=["career", "software-engineering", "portfolio", "github", "junior-dev", "interview-prep"],
        is_educational=True,
        signal_to_noise_score=0.95,
        is_hype_clickbait=False,
        target_category=Category.CAREER,
        difficulty=Difficulty.BEGINNER,
        learning_takeaway="Provides actionable guidance on transitioning from theoretical student to employable software craftsman."
    ),
    Reel(
        id="career_02",
        title="Engineering Craft: Why Clean Code & Refactoring Save Deadlines Before Production Outages",
        creator="PragmaticDev",
        duration_seconds=55,
        primary_genre="Software Craftsmanship",
        transcript="Junior devs think fast code means typing fast. Senior devs know fast delivery comes from maintainable code. When functions are 300 lines with 5 nested if-statements, fixing one bug creates three more. Extract pure helper functions, use descriptive domain naming, and write unit tests before touching legacy code!",
        visual_cues="Refactoring demo showing complex messy spaghetti code transforming into clean, testable modular functions.",
        tags=["career", "clean-code", "refactoring", "software-engineering", "best-practices"],
        is_educational=True,
        signal_to_noise_score=0.93,
        is_hype_clickbait=False,
        target_category=Category.CAREER,
        difficulty=Difficulty.BEGINNER,
        learning_takeaway="Instills industry-standard engineering discipline and code cleanliness principles."
    ),

    # -------------------------------------------------------------
    # Other / Graphics & Low-Level Systems
    # -------------------------------------------------------------
    Reel(
        id="other_01",
        title="3D Graphics & Spatial Partitioning (BVH): How Ray Tracing Calculates 60 FPS",
        creator="GameDevMath",
        duration_seconds=65,
        primary_genre="Graphics & Math",
        transcript="How does a game engine cast millions of light rays without testing every triangle? Bounding Volume Hierarchies (BVH)! The 3D scene is organized into a recursive tree of bounding boxes. A ray only tests geometry inside boxes it intersects — cutting ray-tracing time from O(N) to O(log N) for billions of polygons in real time!",
        visual_cues="3D wireframe mesh displaying nested bounding boxes (AABBs) being culled as camera rays traverse the scene.",
        tags=["other", "graphics-programming", "game-dev", "ray-tracing", "dsa", "bvh-tree"],
        is_educational=True,
        signal_to_noise_score=0.95,
        is_hype_clickbait=False,
        target_category=Category.OTHER,
        difficulty=Difficulty.INTERMEDIATE,
        learning_takeaway="Connects gaming excitement to spatial data structures and graphics pipeline math."
    ),

    # -------------------------------------------------------------
    # NEGATIVE SAMPLES / HYPE TRAPS (To demonstrate active filtering)
    # -------------------------------------------------------------
    Reel(
        id="trap_hype_01",
        title="10 AI Tools That Will Get You a Job in 5 Minutes (Zero Coding Required!)",
        creator="HypeGuru",
        duration_seconds=45,
        primary_genre="Clickbait Hype",
        transcript="Stop learning to code! Use these 10 AI tools to make six figures right now! Number 1 is an AI resume rewriter...",
        visual_cues="Flashing dollar signs, robot emojis, quick cuts of websites.",
        tags=["ai", "career", "hustle", "tools", "get-rich"],
        is_educational=False,
        signal_to_noise_score=0.10,
        is_hype_clickbait=True,
        target_category=Category.AI,
        difficulty=Difficulty.BEGINNER,
        learning_takeaway="None - superficial listicle."
    ),
    Reel(
        id="trap_meme_01",
        title="Another Java Semicolon Joke: Why Python Devs Laugh at Java Devs",
        creator="MemeFactory",
        duration_seconds=30,
        primary_genre="Shallow Meme",
        transcript="Haha look at Java with public static void main and semicolons! Python is just print('hello') haha!",
        visual_cues="Laughing sound effects and looping meme gif.",
        tags=["java", "python", "meme", "jokes"],
        is_educational=False,
        signal_to_noise_score=0.15,
        is_hype_clickbait=False,
        target_category=Category.JAVA,
        difficulty=Difficulty.BEGINNER,
        learning_takeaway="None - repetitive syntax meme."
    )
]
