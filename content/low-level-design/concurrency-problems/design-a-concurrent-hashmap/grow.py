"""The longest single call while a map grows. Run it with: python3 grow.py
It starts build/Grow.java, which uses build/SignMap.java and build/StripedMap.java."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
import java
sys.exit(java.run("Grow", options=("-XX:+UseParallelGC", "-Xms5g", "-Xmx5g", "-Xmn3500m",
                                   "--add-opens", "java.base/java.util.concurrent=ALL-UNNAMED")))
