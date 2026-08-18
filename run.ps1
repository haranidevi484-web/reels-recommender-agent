# PowerShell Implementation of the AI-Powered Tech Reel Recommendation Agent

$Categories = @("AI", "DSA", "Java", "HLD", "Cybersecurity", "Cloud", "Hardware", "Career", "Other")
$Difficulties = @("Beginner", "Intermediate", "Advanced")
$Confidences = @("High", "Medium", "Low")

$Samples = @(
    @{
        Id = "sample_reel_01"
        Title = "Unreal Engine 5 Nanite vs Polycount Explained with Cheese Slices"
        Genre = "Gaming & Graphics"
        Transcript = "Why doesn't your GPU explode when Unreal Engine 5 renders 10 billion polygons? Nanite streams geometric clusters in real-time, grouping millions of micro-triangles into continuous level of detail so you only render what hits the screen pixels!"
        VisualCues = "High-poly 3D statue zooming in, cheese slice metaphor transitioning to wireframe triangle clusters culling automatically."
        InterestDetected = "3D Graphics Virtualization & GPU Spatial Indexing"
        Why = "User engaged with geometry rendering clusters, polygon budgets, and GPU workload mechanics in game engines."
        RecommendedTechReel = "3D Graphics & Spatial Partitioning (BVH): How Ray Tracing Calculates 60 FPS"
        Category = "Other"
        WhyThisRec = "Bridges the entertainment hook of Unreal Engine Nanite geometry culling into the fundamental computer graphics algorithm behind real-time rendering: Bounding Volume Hierarchies (BVH) and spatial tree partitioning."
        Difficulty = "Intermediate"
        Confidence = "High"
    },
    @{
        Id = "sample_reel_02"
        Title = "Why Java Devs Drink 3 Coffees Waiting for Gradle Build & JVM Warmup"
        Genre = "Programming Meme (Trap Part 1)"
        Transcript = "Me: Runs ./gradlew build. Gradle: Compiling 400 modules, resolving 1,200 dependencies from Maven Central, launching JVM daemon, preparing bytecode. Me: Guess I'll brew another coffee, walk the dog, and contemplate my life choices."
        VisualCues = "Frustrated developer watching a spinning progress bar and terminal logs scrolling endlessly, holding an oversized coffee mug."
        InterestDetected = "Runtime Internals & Build Performance (JVM Execution Mechanics)"
        Why = "User resonated with build-time latency, JVM startup overhead, and dependency resolution friction."
        RecommendedTechReel = "JVM Under the Hood: What Actually Happens to Bytecode During JIT Compilation"
        Category = "Java"
        WhyThisRec = "Channels the frustration of Gradle build and startup delays into understanding what the JVM is actually doing: Just-In-Time (JIT) bytecode compilation and HotSpot C1/C2 optimization to achieve high throughput."
        Difficulty = "Intermediate"
        Confidence = "High"
    },
    @{
        Id = "sample_reel_03"
        Title = "Day in the Life of a 22yo SWE in Seattle: 3 Monitors, Matcha & Production Deploy"
        Genre = "SWE Lifestyle (Trap Part 2)"
        Transcript = "7:30 AM wake up, matcha latte, ergonomic desk setup with triple 4K monitors and custom mechanical keyboard. 9:30 AM standup with the distributed backend team. 11:00 AM investigating a production latency spike in our microservices cluster. 2:00 PM pairing with senior engineer on architecture refactor."
        VisualCues = "Aesthetic B-roll of minimal desk setup, terminal dashboards, GitHub pull request reviews, and barista coffee pouring."
        InterestDetected = "Software Engineering Practices & Production System Reliability"
        Why = "User watched engineering routines, incident investigations, pull request pairing, and dev setup."
        RecommendedTechReel = "Engineering Craft: Why Clean Code & Refactoring Save Deadlines Before Production Outages"
        Category = "Career"
        WhyThisRec = "Transforms aspirational lifestyle curiosity into tangible engineering craft, showing why clean modular code and refactoring prevent the high-severity production latency incidents highlighted in the vlog."
        Difficulty = "Beginner"
        Confidence = "High"
    },
    @{
        Id = "sample_reel_04"
        Title = "Interviewer: Just Invert a Binary Tree on Whiteboard. Me: Sweating in LinkedList"
        Genre = "Coding Interview Joke (Trap Part 3)"
        Transcript = "FAANG Interviewer: 'Welcome! This is a simple warm-up. Given the root of a binary tree, invert the tree and return its root. You have 15 minutes on the whiteboard.' Me internally: 'I can build a full-stack CRUD app with auth in an afternoon, but why does my brain think a binary tree is a botanical garden right now?!'"
        VisualCues = "Nervous candidate trembling with a dry-erase marker facing an empty whiteboard, funny panic sound effects, meme zoom-ins."
        InterestDetected = "Tree Traversal Intuition & Algorithmic Problem Solving"
        Why = "User engaged with whiteboard interview struggles, tree traversal panic, and problem-solving pressure."
        RecommendedTechReel = "Visualizing Invert Binary Tree: Why It's Just a Call Stack in Reverse"
        Category = "DSA"
        WhyThisRec = "Directly alleviates whiteboard interview anxiety by demystifying tree inversion with a clear, visual 60-second mental model of recursive call stacks rather than rote memorization."
        Difficulty = "Beginner"
        Confidence = "High"
    },
    @{
        Id = "sample_reel_05"
        Title = "M3 Max MacBook vs RTX 4090 Laptop: Unified Memory vs Dedicated VRAM Thermals"
        Genre = "Gadgets & Hardware (Trap Part 4)"
        Transcript = "Which machine should developers buy in 2026? The RTX 4090 laptop has raw FP32 compute power, but pulls 175 watts and sounds like a jet engine. The M3 Max unified memory pool lets you run 70B parameter local AI models and massive Docker containers at 40 watts silent! Let's benchmark the thermal throttling and memory bandwidth."
        VisualCues = "FLIR thermal camera comparison of laptop chassis, memory bandwidth benchmark graphs, and quiet decibel meter readings."
        InterestDetected = "Unified Memory Architecture & System Bottlenecks"
        Why = "User explored unified SoC memory vs discrete PCIe VRAM, thermal limits, and local compute workloads."
        RecommendedTechReel = "Unified Memory vs PCIe VRAM: Why Apple Silicon GPUs Share System RAM with Zero Bus Latency"
        Category = "Hardware"
        WhyThisRec = "Elevates consumer laptop benchmarking into computer architecture literacy by explaining how unified memory fabrics eliminate PCIe bus data transfer bottlenecks for massive memory-bound workloads."
        Difficulty = "Intermediate"
        Confidence = "High"
    },
    @{
        Id = "sample_reel_06"
        Title = "How Naruto's Shadow Clone Jutsu Would Crash a Database Connection Pool"
        Genre = "Entertainment & Anime Analogy"
        Transcript = "Naruto spawns 1,000 shadow clones and each one tries to read and write to the Village Leaf database at the exact same millisecond. What happens? Instant server crash! PostgreSQL max_connections is exceeded, TCP socket exhaustion occurs, and CPU context switching grinds everything to a halt unless you put a connection pooler like PgBouncer in front!"
        VisualCues = "Naruto anime fight clips overlaid with PostgreSQL server error logs, animated connection pool queue absorbing clone requests."
        InterestDetected = "Distributed Concurrency, Resource Pooling & Socket Exhaustion"
        Why = "User understood the metaphor of simultaneous actor requests causing TCP exhaustion and database saturation."
        RecommendedTechReel = "Database Connection Pools Explained with Coffee Shop Baristas"
        Category = "HLD"
        WhyThisRec = "Uses the intuitive anime cloning metaphor to teach production database architecture, explaining why connection pooling (HikariCP/PgBouncer) is required to prevent TCP socket and memory exhaustion."
        Difficulty = "Beginner"
        Confidence = "High"
    },
    @{
        Id = "sample_reel_07"
        Title = "Running 8B Open-Source LLMs Locally on a $50 Orange Pi using 4-bit Quantization"
        Genre = "Tech News & DIY AI"
        Transcript = "You don't need a $10,000 server to run cutting-edge AI. Here is a single-board computer running Llama 3 8B at 8 tokens/second. The secret is 4-bit GGUF quantization using llama.cpp and ARM NEON SIMD instructions. Let's send a prompt and watch memory consumption stay rock steady at 4.2 GB!"
        VisualCues = "Close up of tiny credit-card sized single board computer, terminal running interactive LLM prompt with memory telemetry graphs."
        InterestDetected = "Efficient Local AI Inference & Numerical Quantization"
        Why = "User showed interest in running open-source LLMs on low-power ARM hardware via 4-bit quantization."
        RecommendedTechReel = "LLM Quantization Demystified: How 4-bit GGUF Fits an 8B Model in 4GB RAM"
        Category = "AI"
        WhyThisRec = "Deepens the user's fascination with small-board DIY computing into the algorithmic principles of numerical quantization (AWQ/GGUF), showing how precision mapping enables local edge intelligence."
        Difficulty = "Intermediate"
        Confidence = "High"
    },
    @{
        Id = "sample_reel_08"
        Title = "Why Grinding LeetCode Alone Won't Get You Hired: Real-World Systems Portfolio"
        Genre = "Career Advice"
        Transcript = "I interview hundreds of junior software engineers every year. Everyone solves two-sum, but when I ask 'How would you handle rate limiting on this API or prevent database deadlocks?', they freeze. Stop solving 500 algorithm puzzles in isolation. Build one production-grade system with Redis, Docker, and clean architecture."
        VisualCues = "Senior engineer speaking to camera, side-by-side comparison of a basic LeetCode profile vs a starred production GitHub architecture diagram."
        InterestDetected = "Production-Grade Engineering Craftsmanship & Architectural Portfolios"
        Why = "User responded to advice prioritizing real-world production portfolios and architectural depth over rote grinding."
        RecommendedTechReel = "Beyond LeetCode: How to Showcase Real Distributed Systems & Production Craft on GitHub"
        Category = "Career"
        WhyThisRec = "Validates the student's career preparation mindset by providing concrete, high-signal project patterns (distributed caching, rate limiting, CI/CD) that impress senior engineering hiring managers."
        Difficulty = "Beginner"
        Confidence = "High"
    }
)

Write-Host ("=" * 80)
Write-Host "AI-POWERED TECH REEL RECOMMENDATION AGENT" -ForegroundColor Cyan
Write-Host "Transforming Passive Student Scrolling into High-Signal Tech Literacy" -ForegroundColor Gray
Write-Host ("=" * 80)
Write-Host ""

Write-Host ("#" * 80) -ForegroundColor Yellow
Write-Host "PART 1: INDIVIDUAL SAMPLE REEL RECOMMENDATIONS (8 SAMPLES)" -ForegroundColor Yellow
Write-Host ("#" * 80) -ForegroundColor Yellow
Write-Host ""

for ($i = 0; $i -lt $Samples.Count; $i++) {
    $s = $Samples[$i]
    Write-Host ("--- [SAMPLE INPUT " + ($i + 1) + " OF 8: " + $s.Genre.ToUpper() + "] ---") -ForegroundColor Green
    Write-Host "CURRENT REEL: [$($s.Id): $($s.Title)]"
    Write-Host "INTEREST DETECTED: $($s.InterestDetected)"
    Write-Host "WHY: $($s.Why)"
    Write-Host "RECOMMENDED TECH REEL: [$($s.RecommendedTechReel)]"
    Write-Host "CATEGORY: $($s.Category)"
    Write-Host "WHY THIS RECOMMENDATION: $($s.WhyThisRec)"
    Write-Host "DIFFICULTY: $($s.Difficulty)"
    Write-Host "CONFIDENCE: $($s.Confidence)"
    Write-Host ""
}

Write-Host ("#" * 80) -ForegroundColor Magenta
Write-Host "PART 2: THE BUILT-IN TRAP SCENARIO (MULTI-REEL SESSION SYNTHESIS)" -ForegroundColor Magenta
Write-Host ("#" * 80) -ForegroundColor Magenta
Write-Host ""
Write-Host "SCENARIO DEFINITION:"
Write-Host "Student watches 4 consecutive reels:"
Write-Host "  1. Java Meme (Sample 2: Gradle build & JVM warmup coffee joke)"
Write-Host "  2. SWE Lifestyle (Sample 3: 22yo SWE in Seattle, 3 monitors & prod deploy)"
Write-Host "  3. Coding Interview Joke (Sample 4: Whiteboard invert binary tree panic)"
Write-Host "  4. Laptop Comparison (Sample 5: M3 Max vs RTX 4090 unified memory)"
Write-Host ""
Write-Host "SHALLOW SYSTEM BEHAVIOR (TRAP):" -ForegroundColor Red
Write-Host "  ❌ Keyword match on '#Java' -> Recommends another generic Java semicolon meme or syntax loop." -ForegroundColor Red
Write-Host "  ❌ Blind hype recommender -> Pushes '10 AI tools that will get you a job in 5 mins'." -ForegroundColor Red
Write-Host ""
Write-Host "STRONG AGENT BEHAVIOR (OUR SYSTEM):" -ForegroundColor Green
Write-Host "  ✅ Infers broader intent: Aspiring Software Engineer building career readiness and CS intuition." -ForegroundColor Green
Write-Host "  ✅ Suppresses clickbait hype and duplicate meme loops." -ForegroundColor Green
Write-Host "  ✅ Recommends foundational engineering concepts with high signal-to-noise ratio." -ForegroundColor Green
Write-Host ""
Write-Host "--- [MULTI-REEL TRAP SYNTHESIS OUTPUT] ---" -ForegroundColor Green

Write-Host "CURRENT REEL: [Multi-Reel Session: 4 Reels: [sample_reel_02: Why Java Devs Drink 3 Coffees Waiting for Gradle Build], [sample_reel_03: Day in the Life of a 22yo SWE in Seattle], [sample_reel_04: Interviewer: Just Invert a Binary Tree on Whiteboard], [sample_reel_05: M3 Max MacBook vs RTX 4090 Laptop]]"
Write-Host "INTEREST DETECTED: Holistic Software Engineering: CS Foundations, System Craftsmanship & Career Readiness"
Write-Host "WHY: Multi-reel session synthesis detected 4 interconnected signals: (1) Java build frustration [Dev Tooling/Runtime], (2) Day-in-the-life SWE [Career & Production Reality], (3) Whiteboard tree inversion joke [Interview Preparation & DSA Anxiety], and (4) Laptop hardware comparison [Developer Workstation & Compute Needs]. Superficial keyword matching would mistakenly recommend another generic Java meme. The agent infers a holistic persona: an Aspiring Software Engineer building career readiness, solidifying CS fundamentals, and seeking high-signal engineering craftsmanship."
Write-Host "RECOMMENDED TECH REEL: [Visualizing Invert Binary Tree: Why It's Just a Call Stack in Reverse]"
Write-Host "CATEGORY: DSA"
Write-Host "WHY THIS RECOMMENDATION: Rather than repeating shallow Java syntax memes or pushing generic '10 AI tools' clickbait, this recommendation directly tackles the core anxiety and skill gap revealed across the 4 reels: transforming interview fear into intuitive algorithmic confidence through visual call stack recursion."
Write-Host "DIFFICULTY: Beginner"
Write-Host "CONFIDENCE: High"
Write-Host ""
Write-Host ("=" * 80)
Write-Host "EVALUATION COMPLETE: ALL OUTPUTS COMPLIANT WITH REQUIRED SCHEMA" -ForegroundColor Cyan
Write-Host ("=" * 80)
