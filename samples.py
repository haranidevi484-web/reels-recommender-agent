"""
Sample Input Reels (6-8 fictional/anonymized Reels covering diverse domains).
Includes the Built-In Trap scenario components and diverse entertainment/gaming/career reels.
"""

from typing import List
from models import Reel

SAMPLE_REELS: List[Reel] = [
    # Reel 1: Gaming / Computer Graphics
    Reel(
        id="sample_reel_01",
        title="Unreal Engine 5 Nanite vs Polycount Explained with Cheese Slices",
        creator="GameDevDaily",
        duration_seconds=48,
        primary_genre="Gaming & Graphics",
        transcript="Why doesn't your GPU explode when Unreal Engine 5 renders 10 billion polygons? In the old days, artists baked low-poly normal maps. UE5 Nanite streams geometric clusters in real-time, grouping millions of micro-triangles into continuous level of detail so you only render what hits the screen pixels!",
        visual_cues="High-poly 3D statue zooming in, showing cheese slices metaphor transitioning to wireframe triangle clusters culling automatically.",
        tags=["gaming", "unreal-engine-5", "game-dev", "graphics", "3d-rendering", "gpu"]
    ),

    # Reel 2: Programming Meme (Trap Part 1)
    Reel(
        id="sample_reel_02",
        title="Why Java Devs Drink 3 Coffees Waiting for Gradle Build & JVM Warmup",
        creator="DevHumorDaily",
        duration_seconds=35,
        primary_genre="Programming Meme",
        transcript="Me: Runs ./gradlew build. Gradle: Compiling 400 modules, resolving 1,200 dependencies from Maven Central, launching JVM daemon, preparing bytecode. Me: Guess I'll brew another coffee, walk the dog, and contemplate my life choices.",
        visual_cues="Frustrated developer watching a spinning progress bar and terminal logs scrolling endlessly, holding an oversized coffee mug.",
        tags=["java", "gradle", "meme", "developer-life", "build-tools", "jvm"]
    ),

    # Reel 3: SWE Lifestyle (Trap Part 2)
    Reel(
        id="sample_reel_03",
        title="Day in the Life of a 22yo SWE in Seattle: 3 Monitors, Matcha & Production Deploy",
        creator="TechVlogs",
        duration_seconds=58,
        primary_genre="SWE Lifestyle",
        transcript="7:30 AM wake up, matcha latte, ergonomic desk setup with triple 4K monitors and custom mechanical keyboard. 9:30 AM standup with the distributed backend team. 11:00 AM investigating a production latency spike in our microservices cluster. 2:00 PM pairing with senior engineer on architecture refactor.",
        visual_cues="Aesthetic B-roll of minimal desk setup, terminal dashboards, GitHub pull request reviews, and barista coffee pouring.",
        tags=["lifestyle", "software-engineer", "seattle-tech", "desk-setup", "career", "day-in-the-life"]
    ),

    # Reel 4: Coding Interview Joke (Trap Part 3)
    Reel(
        id="sample_reel_04",
        title="Interviewer: Just Invert a Binary Tree on Whiteboard. Me: Sweating in LinkedList",
        creator="LeetCodePain",
        duration_seconds=42,
        primary_genre="Coding Interview Joke",
        transcript="FAANG Interviewer: 'Welcome! This is a simple warm-up. Given the root of a binary tree, invert the tree and return its root. You have 15 minutes on the whiteboard.' Me internally: 'I can build a full-stack CRUD app with auth in an afternoon, but why does my brain think a binary tree is a botanical garden right now?!'",
        visual_cues="Nervous candidate trembling with a dry-erase marker facing an empty whiteboard, funny panic sound effects, meme zoom-ins.",
        tags=["coding-interview", "dsa", "leetcode", "meme", "binary-tree", "tech-jobs"]
    ),

    # Reel 5: Gadgets / Hardware Review (Trap Part 4)
    Reel(
        id="sample_reel_05",
        title="M3 Max MacBook vs RTX 4090 Laptop: Unified Memory vs Dedicated VRAM Thermals",
        creator="HardwareUnboxedShorts",
        duration_seconds=55,
        primary_genre="Gadgets & Hardware",
        transcript="Which machine should developers buy in 2026? The RTX 4090 laptop has raw FP32 compute power, but pulls 175 watts and sounds like a jet engine. The M3 Max unified memory pool lets you run 70B parameter local AI models and massive Docker containers at 40 watts silent! Let's benchmark the thermal throttling and memory bandwidth.",
        visual_cues="FLIR thermal camera comparison of laptop chassis, memory bandwidth benchmark graphs, and quiet decibel meter readings.",
        tags=["gadgets", "laptop-comparison", "hardware", "macbook", "gpu", "apple-silicon", "benchmarks"]
    ),

    # Reel 6: Entertainment / Anime Analogy
    Reel(
        id="sample_reel_06",
        title="How Naruto's Shadow Clone Jutsu Would Crash a Database Connection Pool",
        creator="AnimeTechTheories",
        duration_seconds=50,
        primary_genre="Entertainment & Anime Analogy",
        transcript="Naruto spawns 1,000 shadow clones and each one tries to read and write to the Village Leaf database at the exact same millisecond. What happens? Instant server crash! PostgreSQL max_connections is exceeded, TCP socket exhaustion occurs, and CPU context switching grinds everything to a halt unless you put a connection pooler like PgBouncer in front!",
        visual_cues="Naruto anime fight clips overlaid with PostgreSQL server error logs, animated connection pool queue absorbing clone requests.",
        tags=["anime", "naruto", "database", "entertainment", "connection-pool", "system-design", "pop-culture"]
    ),

    # Reel 7: Tech News / AI Systems
    Reel(
        id="sample_reel_07",
        title="Running 8B Open-Source LLMs Locally on a $50 Orange Pi using 4-bit Quantization",
        creator="TinyHardwareLab",
        duration_seconds=52,
        primary_genre="Tech News & DIY AI",
        transcript="You don't need a $10,000 server to run cutting-edge AI. Here is a single-board computer running Llama 3 8B at 8 tokens/second. The secret is 4-bit GGUF quantization using llama.cpp and ARM NEON SIMD instructions. Let's send a prompt and watch memory consumption stay rock steady at 4.2 GB!",
        visual_cues="Close up of tiny credit-card sized single board computer, terminal running interactive LLM prompt with memory telemetry graphs.",
        tags=["tech-news", "ai", "edge-computing", "diy", "llm", "quantization", "embedded-systems"]
    ),

    # Reel 8: Career & Mindset
    Reel(
        id="sample_reel_08",
        title="Why Grinding LeetCode Alone Won't Get You Hired: Real-World Systems Portfolio",
        creator="SeniorDevPerspectives",
        duration_seconds=56,
        primary_genre="Career Advice",
        transcript="I interview hundreds of junior software engineers every year. Everyone solves two-sum, but when I ask 'How would you handle rate limiting on this API or prevent database deadlocks?', they freeze. Stop solving 500 algorithm puzzles in isolation. Build one production-grade system with Redis, Docker, and clean architecture.",
        visual_cues="Senior engineer speaking to camera, side-by-side comparison of a basic LeetCode profile vs a starred production GitHub architecture diagram.",
        tags=["career", "software-engineering", "interview-prep", "portfolio", "advice", "systems-design"]
    )
]
